package client;

import java.io.*;
import java.net.Socket;
import java.nio.file.*;
import java.util.Scanner;

public class ChatClient {
    private static final String TOKEN_FILE = "token.txt";

    public static void main(String[] args) {
        String serverAddress = "localhost";
        int port = 12345;

        try (Socket socket = new Socket(serverAddress, port);
             BufferedReader in = new BufferedReader(new InputStreamReader(socket.getInputStream()));
             BufferedWriter out = new BufferedWriter(new OutputStreamWriter(socket.getOutputStream()));
             Scanner scanner = new Scanner(System.in)) {

            System.out.println(in.readLine()); // Bem-vindo
            System.out.println(in.readLine()); // Tens token?

            // Decide automaticamente se vai usar token com base na existência do ficheiro
            if (Files.exists(Paths.get(TOKEN_FILE))) {
                out.write("s\n");
                out.flush();

                String token = Files.readString(Paths.get(TOKEN_FILE)).trim();
                System.out.println(in.readLine()); // Introduz o teu token
                out.write(token + "\n");
                out.flush();

                String response;
                while ((response = in.readLine()) != null) {
                    System.out.println(response);
                    if (response.startsWith("Podes continuar a enviar mensagens.")) {
                        break;
                    }
                    if (response.contains("Token inválido") || response.contains("número máximo")) {
                        System.out.println("⚠️ Token falhou. A ligação será encerrada.");
                        return;
                    }
                }

            } else {
                out.write("n\n");
                out.flush();
            }

            // Se não autenticado por token, faz login normal
            if (!Files.exists(Paths.get(TOKEN_FILE))) {
                while (true) {
                    System.out.println(in.readLine()); // username
                    String username = scanner.nextLine();
                    out.write(username + "\n");
                    out.flush();

                    System.out.println(in.readLine()); // password
                    String password = scanner.nextLine();
                    out.write(password + "\n");
                    out.flush();

                    String tokenLine = in.readLine();
                    System.out.println(tokenLine);

                    if (tokenLine != null && tokenLine.startsWith("Autenticação bem-sucedida! O teu token é:")) {
                        String token = tokenLine.substring(tokenLine.indexOf(":") + 1).trim();
                        try (BufferedWriter tokenWriter = Files.newBufferedWriter(Paths.get(TOKEN_FILE))) {
                            tokenWriter.write(token);
                            tokenWriter.flush();
                            System.out.println("Token guardado com sucesso em " + TOKEN_FILE);
                        } catch (IOException e) {
                            System.out.println("Erro ao guardar o token: " + e.getMessage());
                        }

                    }

                    // Ler linhas seguintes até "Podes começar a enviar mensagens" ou erro
                    String response;
                    boolean success = false;
                    while ((response = in.readLine()) != null) {
                        System.out.println(response);
                        if (response.contains("Podes começar a enviar mensagens.")) {
                            success = true;
                            break;
                        }
                        if (response.contains("Conexão encerrada.")) {
                            return;
                        }
                    }

                    if (success) break;
                    else return;
                }

            }

            // Começa a ouvir mensagens do servidor numa thread
            Thread readerThread = new Thread(() -> {
                try {
                    String response;
                    while ((response = in.readLine()) != null) {
                        System.out.println(response);
                    }
                } catch (IOException ignored) {}
            });
            readerThread.start();

            // Enviar mensagens
            while (true) {
                String input = scanner.nextLine();
                out.write(input + "\n");
                out.flush();
            }

        } catch (IOException e) {
            System.out.println("Erro ao ligar ao servidor: " + e.getMessage());
        }
    }
}
