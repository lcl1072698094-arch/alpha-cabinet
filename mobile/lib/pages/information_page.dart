import 'package:flutter/material.dart';
import '../services/api_service.dart';

class InformationPage extends StatefulWidget {
  const InformationPage({super.key});

  @override
  State<InformationPage> createState() => _InformationPageState();
}

class _InformationPageState extends State<InformationPage> {
  List<dynamic> _sources = [];
  bool _loading = true;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() => _loading = true);
    try {
      final data = await ApiService.getWatchSources();
      if (mounted) setState(() => _sources = data);
    } catch (_) {}
    if (mounted) setState(() => _loading = false);
  }

  void _showAddDialog() {
    final platformCtrl = TextEditingController();
    final idCtrl = TextEditingController();
    final nameCtrl = TextEditingController();

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('添加关注源'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            TextField(controller: platformCtrl, decoration: const InputDecoration(labelText: '平台', hintText: 'bilibili / weibo / gzh')),
            TextField(controller: idCtrl, decoration: const InputDecoration(labelText: 'UP主ID')),
            TextField(controller: nameCtrl, decoration: const InputDecoration(labelText: '显示名称')),
          ],
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('取消')),
          FilledButton(
            onPressed: () async {
              await ApiService.addWatchSource(platformCtrl.text, idCtrl.text, nameCtrl.text);
              if (ctx.mounted) Navigator.pop(ctx);
              _load();
            },
            child: const Text('添加'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: _loading
          ? const Center(child: CircularProgressIndicator())
          : ListView(
              padding: const EdgeInsets.all(16),
              children: [
                Text('信息收集', style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 8),
                Text('行情数据 + 关注UP主动态', style: TextStyle(color: Colors.grey[500])),
                const SizedBox(height: 16),
                // 行情快捷查询
                Card(
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text('实时行情', style: Theme.of(context).textTheme.titleMedium),
                        const SizedBox(height: 12),
                        TextField(
                          decoration: const InputDecoration(
                            labelText: '输入代码查询',
                            prefixIcon: Icon(Icons.search),
                            border: OutlineInputBorder(),
                          ),
                          onSubmitted: (v) async {
                            try {
                              final data = await ApiService.getQuote(v);
                              if (mounted) {
                                ScaffoldMessenger.of(context).showSnackBar(
                                  SnackBar(content: Text('${data['name']}: ${data['price']}')),
                                );
                              }
                            } catch (_) {}
                          },
                        ),
                      ],
                    ),
                  ),
                ),
                const SizedBox(height: 16),
                Text('关注的UP主/来源', style: Theme.of(context).textTheme.titleMedium),
                const SizedBox(height: 8),
                if (_sources.isEmpty)
                  Card(
                    child: Padding(
                      padding: const EdgeInsets.all(32),
                      child: Center(child: Text('暂无关注源，点击右下角添加', style: TextStyle(color: Colors.grey[500]))),
                    ),
                  )
                else
                  ..._sources.map((s) => Card(
                        child: ListTile(
                          leading: CircleAvatar(child: Icon(s['platform'] == 'bilibili' ? Icons.videocam : Icons.rss_feed)),
                          title: Text(s['source_name'] ?? ''),
                          subtitle: Text('${s['platform']} · ${s['source_id']}'),
                        ),
                      )),
              ],
            ),
      floatingActionButton: FloatingActionButton(
        onPressed: _showAddDialog,
        child: const Icon(Icons.add),
      ),
    );
  }
}
