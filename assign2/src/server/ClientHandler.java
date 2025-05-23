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
            out.write("Welcome to the chat server!\n");
            out.flush();

            // Step 1: Try token authentication
            String firstLine = in.readLine();
            if (firstLine != null && !firstLine.isBlank()) {
                if (authManager.isValidToken(firstLine)) {
                    this.username = authManager.getUsernameFromToken(firstLine);
                    this.authenticated = true;
                    out.write("Token authentication successful! Welcome back, " + username + "!\n");
                    out.write("You may start sending messages.\n");
                    out.flush();
                } else {
                    out.write("Invalid or expired token.\n");
                    out.flush();
                }
            }

            // Step 2: Fallback to username/password login
            if (!authenticated) {
                int maxAttempts = 3;
                for (int attempts = 1; attempts <= maxAttempts; attempts++) {
                    out.write("Enter username:\n");
                    out.flush();
                    String user = in.readLine();

                    out.write("Enter password:\n");
                    out.flush();
                    String pass = in.readLine();

                    if (authManager.validateCredentials(user, pass)) {
                        this.username = user;
                        this.authenticated = true;
                        String token = authManager.generateToken(user);

                        out.write("Authentication successful! Your token is: " + token + "\n");
                        out.write("Save this token to reconnect without logging in.\n");
                        out.write("You may start sending messages.\n");
                        out.flush();
                        break;
                    } else {
                        out.write("Invalid credentials. Attempt " + attempts + " of " + maxAttempts + "\n");
                        if (attempts == maxAttempts) {
                            out.write("Too many failed attempts. Connection closed.\n");
                        }
                        out.flush();
                    }
                }
            }

            // Step 3: Messaging loop
            if (authenticated) {
                String message;
                while ((message = in.readLine()) != null) {
                    System.out.println(username + ": " + message);
                    out.write("Echo: " + message + "\n");
                    out.flush();
                }
            }

        } catch (IOException e) {
            System.out.println("Client disconnected: " + clientSocket.getInetAddress());
        } finally {
            try {
                clientSocket.close();
            } catch (IOException ignore) {}
        }
    }
}
