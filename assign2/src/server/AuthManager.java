package server;

import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

public class AuthManager {
    private final Map<String, String> userCredentials = new HashMap<>();
    private final Map<String, String> activeTokens = new ConcurrentHashMap<>();

    public AuthManager(String userFilePath) throws IOException {
        loadUsers(userFilePath);
    }

    private void loadUsers(String filePath) throws IOException {
        List<String> lines = Files.readAllLines(Paths.get(filePath));
        for (String line : lines) {
            String[] parts = line.split(":", 2);
            if (parts.length == 2) {
                userCredentials.put(parts[0].trim(), parts[1].trim());
            }
        }
    }

    public boolean validateCredentials(String username, String password) {
        return userCredentials.containsKey(username)
                && userCredentials.get(username).equals(password);
    }

    public String generateToken(String username) {
        String token = UUID.randomUUID().toString();
        activeTokens.put(token, username);
        return token;
    }

    public String getUsernameFromToken(String token) {
        return activeTokens.get(token);
    }

    public boolean isValidToken(String token) {
        return activeTokens.containsKey(token);
    }
}
