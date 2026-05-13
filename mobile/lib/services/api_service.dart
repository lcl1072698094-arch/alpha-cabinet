import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';
import '../config/api_config.dart';

class ApiService {
  static String? _token;

  static Future<void> _loadToken() async {
    final prefs = await SharedPreferences.getInstance();
    _token = prefs.getString('token');
  }

  static Future<void> saveToken(String token) async {
    _token = token;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString('token', token);
  }

  static Future<void> clearToken() async {
    _token = null;
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('token');
  }

  static Map<String, String> get _headers {
    final headers = <String, String>{
      'Content-Type': 'application/json',
    };
    if (_token != null) {
      headers['Authorization'] = 'Bearer $_token';
    }
    return headers;
  }

  // ===== 认证 =====
  static Future<Map<String, dynamic>> login(String username, String password) async {
    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/auth/login'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({'username': username, 'password': password}),
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  static Future<Map<String, dynamic>> register(String username, String password) async {
    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/auth/register'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({'username': username, 'password': password}),
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  // ===== 资产组合 =====
  static Future<List<dynamic>> getPortfolios() async {
    await _loadToken();
    final res = await http.get(
      Uri.parse('${ApiConfig.baseUrl}/portfolio'),
      headers: _headers,
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  static Future<Map<String, dynamic>> createPortfolio(String name, double totalValue, double cash) async {
    await _loadToken();
    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/portfolio'),
      headers: _headers,
      body: jsonEncode({'name': name, 'total_value': totalValue, 'cash_balance': cash}),
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  // ===== 逻辑审计 =====
  static Future<List<dynamic>> getAudits() async {
    await _loadToken();
    final res = await http.get(
      Uri.parse('${ApiConfig.baseUrl}/audit'),
      headers: _headers,
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  static Future<Map<String, dynamic>> createAudit(Map<String, dynamic> data) async {
    await _loadToken();
    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/audit'),
      headers: _headers,
      body: jsonEncode(data),
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  // ===== 大师智囊团 =====
  static Future<Map<String, dynamic>> debate(String symbol, String question) async {
    await _loadToken();
    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/rag/debate'),
      headers: _headers,
      body: jsonEncode({'symbol': symbol, 'question': question}),
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  // ===== 信息收集 =====
  static Future<List<dynamic>> getWatchSources() async {
    await _loadToken();
    final res = await http.get(
      Uri.parse('${ApiConfig.baseUrl}/information/watch'),
      headers: _headers,
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  static Future<Map<String, dynamic>> addWatchSource(String platform, String sourceId, String sourceName) async {
    await _loadToken();
    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/information/watch'),
      headers: _headers,
      body: jsonEncode({'platform': platform, 'source_id': sourceId, 'source_name': sourceName}),
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  static Future<List<dynamic>> getAlerts() async {
    await _loadToken();
    final res = await http.get(
      Uri.parse('${ApiConfig.baseUrl}/information/alerts'),
      headers: _headers,
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }

  // ===== 行情 =====
  static Future<Map<String, dynamic>> getQuote(String symbol) async {
    await _loadToken();
    final res = await http.get(
      Uri.parse('${ApiConfig.baseUrl}/information/market/quote/$symbol'),
      headers: _headers,
    ).timeout(ApiConfig.timeout);
    return jsonDecode(res.body);
  }
}
