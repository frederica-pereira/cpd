package server;

import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;

public class ChatServer {

    public static void main(String[] args) {
        int port = 12345;
        System.out.println("Servidor de chat a correr na porta " + port + "...");

        try (ServerSocket serverSocket = new ServerSocket(port)) {
            while (true) {
                Socket clientSocket = serverSocket.accept();
                System.out.println("Cliente ligado: " + clientSocket.getInetAddress());

                // Criar uma virtual thread por cliente
                Thread.startVirtualThread(() -> {
                    try {
                        new ClientHandler(clientSocket).run();
                    } catch (IOException e) {
                        System.out.println("Erro no cliente: " + e.getMessage());
                    }
                });
            }
        } catch (IOException e) {
            System.out.println("Erro ao iniciar o servidor: " + e.getMessage());
        }
    }
}
