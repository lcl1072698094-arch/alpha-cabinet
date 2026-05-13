import 'package:flutter/material.dart';
import '../services/api_service.dart';

class LogicAuditPage extends StatefulWidget {
  const LogicAuditPage({super.key});

  @override
  State<LogicAuditPage> createState() => _LogicAuditPageState();
}

class _LogicAuditPageState extends State<LogicAuditPage> {
  List<dynamic> _audits = [];
  bool _loading = true;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() => _loading = true);
    try {
      final data = await ApiService.getAudits();
      if (mounted) setState(() => _audits = data);
    } catch (_) {}
    if (mounted) setState(() => _loading = false);
  }

  void _showAddDialog() {
    final symbolCtrl = TextEditingController();
    final nameCtrl = TextEditingController();
    final priceCtrl = TextEditingController();
    final reasonCtrl = TextEditingController();
    final stopLossCtrl = TextEditingController();

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('记录买入逻辑'),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(controller: symbolCtrl, decoration: const InputDecoration(labelText: '代码', hintText: '如 600519')),
              TextField(controller: nameCtrl, decoration: const InputDecoration(labelText: '名称', hintText: '如 贵州茅台')),
              TextField(controller: priceCtrl, decoration: const InputDecoration(labelText: '买入价格'), keyboardType: TextInputType.number),
              TextField(controller: reasonCtrl, decoration: const InputDecoration(labelText: '买入逻辑', hintText: '为什么买？'), maxLines: 3),
              TextField(controller: stopLossCtrl, decoration: const InputDecoration(labelText: '止损位'), keyboardType: TextInputType.number),
            ],
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('取消')),
          FilledButton(
            onPressed: () async {
              await ApiService.createAudit({
                'symbol': symbolCtrl.text,
                'name': nameCtrl.text,
                'buy_price': double.tryParse(priceCtrl.text) ?? 0,
                'buy_reason': reasonCtrl.text,
                'stop_loss': double.tryParse(stopLossCtrl.text),
              });
              if (ctx.mounted) Navigator.pop(ctx);
              _load();
            },
            child: const Text('提交'),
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
          : _audits.isEmpty
              ? Center(
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(Icons.analytics, size: 64, color: Colors.grey[600]),
                      const SizedBox(height: 16),
                      const Text('还没有审计记录'),
                      const SizedBox(height: 8),
                      Text('每次买入时记录逻辑，AI 帮你跟踪验证', style: TextStyle(color: Colors.grey[500])),
                    ],
                  ),
                )
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: _audits.length,
                  itemBuilder: (ctx, i) {
                    final a = _audits[i];
                    return Card(
                      child: ListTile(
                        title: Text('${a['name']} (${a['symbol']})'),
                        subtitle: Text(a['buy_reason'] ?? ''),
                        trailing: Chip(label: Text(a['status'] ?? 'active')),
                      ),
                    );
                  },
                ),
      floatingActionButton: FloatingActionButton(
        onPressed: _showAddDialog,
        child: const Icon(Icons.add),
      ),
    );
  }
}
