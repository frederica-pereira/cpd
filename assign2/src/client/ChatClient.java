package client;

import java.io.*;
import java.net.Socket;
import java.util.Scanner;

public class ChatClient {
    public static void main(String[] args) {
        String serverAddress = "localhost";
        int port = 12345;

        try (Socket socket = new Socket(serverAddress, port);
             BufferedReader in = new BufferedReader(new InputStreamReader(socket.getInputStream()));
             BufferedWriter out = new BufferedWriter(new OutputStreamWriter(socket.getOutputStream()));
             Scanner scanner = new Scanner(System.in)) {

            System.out.println(in.readLine()); // Recebe mensagem de boas-vindas

            // Thread separada para ler mensagens do servidor
            Thread readerThread = new Thread(() -> {
                try {
                    String response;
                    while ((response = in.readLine()) != null) {
                        System.out.println(response);
                    }
                } catch (IOException ignored) {}
            });
            readerThread.start();

            // Enviar mensagens para o servidor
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
