
package com.example.gateway;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestTemplate;

@RestController
@RequestMapping("/api/real-estate")
public class PredictionController {

    private final RestTemplate restTemplate = new RestTemplate();
    private final String predictionServiceUrl = "http://localhost:8000/predict";

    @PostMapping("/predict")
    public ResponseEntity<String> predict(@RequestBody String predictionRequestJson) {
        // In a full system, this controller would call the Python service via gRPC.
        // For this demo, we just forward the JSON body to the FastAPI REST endpoint.
        String response = restTemplate.postForObject(predictionServiceUrl, predictionRequestJson, String.class);
        return ResponseEntity.ok(response);
    }

    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("gateway-service: ok");
    }
}
