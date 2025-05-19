package server;

import java.io.*;
import java.net.Socket;

public class ClientHandler implements Runnable {
    private final Socket clientSocket;
    private final BufferedReader in;
    private final BufferedWriter out;
    private final AuthManager authManager;
    private String username;
    private boolean authenticated = false;

    public ClientHandler(Socket socket, AuthManager authManager) throws IOException {
        this.clientSocket = socket;
        this.authManager = authManager;
        this.in = new BufferedReader(new InputStreamReader(clientSocket.getInputStream()));
        this.out = new BufferedWriter(new OutputStreamWriter(clientSocket.getOutputStream()));
    }

    @Override
    public void run() {
        try {
            out.write("Bem-vindo ao servidor de chat!\n");
            out.write("Tens um token de sessão? (s/n)\n");
            out.flush();

            String hasToken = in.readLine();

            if ("s".equalsIgnoreCase(hasToken)) {
                int maxTokenAttempts = 3;
                for (int attempt = 1; attempt <= maxTokenAttempts; attempt++) {
                    out.write("Introduz o teu token:\n");
                    out.flush();
                    String token = in.readLine();

                    if (authManager.isValidToken(token)) {
                        this.username = authManager.getUsernameFromToken(token);
                        this.authenticated = true;

                        out.write("Autenticação por token bem-sucedida! Olá novamente, " + username + "!\n");
                        out.write("Podes continuar a enviar mensagens.\n");
                        out.flush();
                        break;
                    } else {
                        out.write("Token inválido. Tentativa " + attempt + " de " + maxTokenAttempts + "\n");
                        if (attempt == maxTokenAttempts) {
                            out.write("Número máximo de tentativas de token atingido. A ligação será encerrada.\n");
                            out.flush();
                            return;
                        }
                        out.flush();
                    }
                }
            }


            // Se ainda não estiver autenticado, pedir login por utilizador/password
            if (!authenticated) {
                int maxAttempts = 3;

                for (int attempts = 1; attempts <= maxAttempts; attempts++) {
                    out.write("Introduz o teu nome de utilizador:\n");
                    out.flush();
                    String user = in.readLine();

                    out.write("Introduz a tua palavra-passe:\n");
                    out.flush();
                    String pass = in.readLine();

                    if (authManager.validateCredentials(user, pass)) {
                        this.username = user;
                        this.authenticated = true;
                        String token = authManager.generateToken(user);

                        out.write("Autenticação bem-sucedida! O teu token é: " + token + "\n");
                        out.write("Guarda este token para usares em caso de reconexão.\n");
                        out.write("Podes começar a enviar mensagens.\n");
                        out.flush();
                        break;
                    } else {
                        out.write("Credenciais inválidas. Tentativa " + attempts + " de " + maxAttempts + "\n");
                        if (attempts == maxAttempts) {
                            out.write("Número máximo de tentativas atingido. Conexão encerrada.\n");
                        }
                        out.flush();
                    }
                }
            }

            if (authenticated) {
                String message;
                while ((message = in.readLine()) != null) {
                    System.out.println(username + ": " + message);
                    out.write("Eco: " + message + "\n");
                    out.flush();
                }
            }

        } catch (IOException e) {
            System.out.println("Cliente desconectado: " + clientSocket.getInetAddress());
        } finally {
            try {
                clientSocket.close();
            } catch (IOException ignore) {}
        }
    }
}
