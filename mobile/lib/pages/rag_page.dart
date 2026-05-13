import 'package:flutter/material.dart';
import '../services/api_service.dart';

class RagPage extends StatefulWidget {
  const RagPage({super.key});

  @override
  State<RagPage> createState() => _RagPageState();
}

class _RagPageState extends State<RagPage> {
  final _symbolCtrl = TextEditingController();
  final _questionCtrl = TextEditingController();
  bool _loading = false;
  Map<String, dynamic>? _result;

  Future<void> _debate() async {
    if (_symbolCtrl.text.isEmpty || _questionCtrl.text.isEmpty) return;
    setState(() => _loading = true);
    try {
      final res = await ApiService.debate(_symbolCtrl.text, _questionCtrl.text);
      if (mounted) setState(() => _result = res);
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('请求失败: $e')));
      }
    }
    if (mounted) setState(() => _loading = false);
  }

  @override
  void dispose() {
    _symbolCtrl.dispose();
    _questionCtrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text('大师智囊团', style: Theme.of(context).textTheme.titleLarge),
        const SizedBox(height: 8),
        Text('让巴菲特、索罗斯等大师为你出谋划策', style: TextStyle(color: Colors.grey[500])),
        const SizedBox(height: 24),
        TextField(
          controller: _symbolCtrl,
          decoration: const InputDecoration(labelText: '标的代码', hintText: '如 600519', prefixIcon: Icon(Icons.search)),
        ),
        const SizedBox(height: 16),
        TextField(
          controller: _questionCtrl,
          decoration: const InputDecoration(labelText: '你的问题', hintText: '如：现在可以买入吗？'),
          maxLines: 3,
        ),
        const SizedBox(height: 16),
        SizedBox(
          width: double.infinity,
          child: FilledButton.icon(
            onPressed: _loading ? null : _debate,
            icon: _loading ? const SizedBox(width: 20, height: 20, child: CircularProgressIndicator(strokeWidth: 2)) : const Icon(Icons.psychology),
            label: Text(_loading ? '大师们正在思考...' : '发起辩论'),
          ),
        ),
        if (_result != null) ...[
          const SizedBox(height: 24),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('辩论总结', style: Theme.of(context).textTheme.titleMedium),
                  const SizedBox(height: 8),
                  Text(_result!['summary'] ?? ''),
                ],
              ),
            ),
          ),
        ],
      ],
    );
  }
}
