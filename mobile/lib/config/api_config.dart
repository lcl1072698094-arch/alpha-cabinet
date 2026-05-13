class ApiConfig {
  // 你的云服务器地址，部署后修改这里
  static const String baseUrl = 'http://10.0.2.2:8000'; // Android 模拟器用 localhost
  // 真机测试用电脑局域网 IP，例如: 'http://192.168.1.100:8000'

  static const Duration timeout = Duration(seconds: 30);
}
