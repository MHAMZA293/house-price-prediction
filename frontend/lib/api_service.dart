import 'dart:convert';
import 'package:http/http.dart' as http;

/// Change this to your deployed Flask API URL when going live, e.g.
/// "https://house-price-api.onrender.com"
///
/// For local testing:
///   - Android emulator -> "http://10.0.2.2:5000"
///   - iOS simulator / desktop / web -> "http://127.0.0.1:5000"
///   - Physical device -> "http://<your-computer-LAN-IP>:5000"
class ApiConfig {
  static const String baseUrl = String.fromEnvironment(
    'API_BASE_URL',
<<<<<<< HEAD
    defaultValue: 'http://127.0.0.1:5000',
=======
    defaultValue: 'http://10.0.2.2:5000',
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
  );
}

class PredictionResult {
  final double predictedPrice;
  final String currency;
  final String model;

  PredictionResult({
    required this.predictedPrice,
    required this.currency,
    required this.model,
  });

  factory PredictionResult.fromJson(Map<String, dynamic> json) {
    return PredictionResult(
      predictedPrice: (json['predicted_price'] as num).toDouble(),
      currency: json['currency'] as String? ?? '',
      model: json['model'] as String? ?? '',
    );
  }
}

class ApiException implements Exception {
  final String message;
  ApiException(this.message);
  @override
  String toString() => message;
}

class HousePriceApiService {
  final String baseUrl;
  HousePriceApiService({String? baseUrl}) : baseUrl = baseUrl ?? ApiConfig.baseUrl;

  Future<PredictionResult> predictPrice(Map<String, dynamic> features) async {
    final uri = Uri.parse('$baseUrl/predict');
    try {
      final response = await http
          .post(
            uri,
            headers: {'Content-Type': 'application/json'},
            body: jsonEncode(features),
          )
          .timeout(const Duration(seconds: 15));

      final body = jsonDecode(response.body) as Map<String, dynamic>;

      if (response.statusCode == 200) {
        return PredictionResult.fromJson(body);
      } else {
        throw ApiException(body['error']?.toString() ?? 'Prediction failed');
      }
    } on ApiException {
      rethrow;
    } catch (e) {
      throw ApiException('Could not reach server: $e');
    }
  }

  Future<bool> checkHealth() async {
    try {
      final response = await http
          .get(Uri.parse('$baseUrl/health'))
          .timeout(const Duration(seconds: 8));
      return response.statusCode == 200;
    } catch (_) {
      return false;
    }
  }
}
