import 'package:flutter/material.dart';

class MarketWatchPage extends StatelessWidget {
  const MarketWatchPage({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text('智能机会捕手', style: Theme.of(context).textTheme.titleLarge),
        const SizedBox(height: 8),
        Text('监控市场信号，匹配大师逻辑，主动推送机会', style: TextStyle(color: Colors.grey[500])),
        const SizedBox(height: 24),
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                Row(
                  children: [
                    Icon(Icons.show_chart, color: Colors.green[400]),
                    const SizedBox(width: 8),
                    Text('板块监控', style: Theme.of(context).textTheme.titleMedium),
                  ],
                ),
                const SizedBox(height: 16),
                Text('暂无信号', style: TextStyle(color: Colors.grey[500])),
              ],
            ),
          ),
        ),
        const SizedBox(height: 12),
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                Row(
                  children: [
                    Icon(Icons.notifications_active, color: Colors.orange[400]),
                    const SizedBox(width: 8),
                    Text('推送记录', style: Theme.of(context).textTheme.titleMedium),
                  ],
                ),
                const SizedBox(height: 16),
                Text('暂无推送', style: TextStyle(color: Colors.grey[500])),
              ],
            ),
          ),
        ),
      ],
    );
  }
}
