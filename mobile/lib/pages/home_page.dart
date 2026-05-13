import 'package:flutter/material.dart';
import 'login_page.dart';
import 'portfolio_page.dart';
import 'rag_page.dart';
import 'logic_audit_page.dart';
import 'market_watch_page.dart';
import 'information_page.dart';
import 'ocr_page.dart';
import '../services/api_service.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int _currentIndex = 0;

  final _pages = [
    const _DashboardPage(),
    const PortfolioPage(),
    const LogicAuditPage(),
    const RagPage(),
    const MarketWatchPage(),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Alpha-Cabinet'),
        actions: [
          IconButton(
            icon: const Icon(Icons.logout),
            onPressed: () async {
              await ApiService.clearToken();
              if (mounted) {
                Navigator.of(context).pushReplacement(
                  MaterialPageRoute(builder: (_) => const LoginPage()),
                );
              }
            },
          ),
        ],
      ),
      body: _pages[_currentIndex],
      bottomNavigationBar: NavigationBar(
        selectedIndex: _currentIndex,
        onDestinationSelected: (i) => setState(() => _currentIndex = i),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.dashboard), label: '总览'),
          NavigationDestination(icon: Icon(Icons.account_balance_wallet), label: '资产'),
          NavigationDestination(icon: Icon(Icons.analytics), label: '审计'),
          NavigationDestination(icon: Icon(Icons.psychology), label: '智囊团'),
          NavigationDestination(icon: Icon(Icons.trending_up), label: '机会'),
        ],
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          Navigator.of(context).push(MaterialPageRoute(builder: (_) => const OCRPage()));
        },
        child: const Icon(Icons.camera_alt),
      ),
    );
  }
}

class _DashboardPage extends StatelessWidget {
  const _DashboardPage();

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        // 欢迎卡片
        Card(
          child: Padding(
            padding: const EdgeInsets.all(20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('欢迎回到 Alpha-Cabinet', style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 8),
                Text('你的数字投资办公室', style: Theme.of(context).textTheme.bodyMedium?.copyWith(color: Colors.grey)),
              ],
            ),
          ),
        ),
        const SizedBox(height: 16),

        // 功能快捷入口
        _QuickActionCard(
          icon: Icons.camera_alt,
          title: '截图导入',
          subtitle: '手机截图 → AI 自动识别持仓',
          color: Colors.blue,
          onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const OCRPage())),
        ),
        _QuickActionCard(
          icon: Icons.psychology,
          title: '大师智囊团',
          subtitle: '巴菲特、索罗斯等大师为你出谋划策',
          color: Colors.purple,
          onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const RagPage())),
        ),
        _QuickActionCard(
          icon: Icons.analytics,
          title: '逻辑审计',
          subtitle: '记录每笔交易逻辑，AI 跟踪验证',
          color: Colors.orange,
          onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const LogicAuditPage())),
        ),
        _QuickActionCard(
          icon: Icons.rss_feed,
          title: '信息收集',
          subtitle: '行情数据 + 关注UP主动态',
          color: Colors.green,
          onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const InformationPage())),
        ),
      ],
    );
  }
}

class _QuickActionCard extends StatelessWidget {
  final IconData icon;
  final String title;
  final String subtitle;
  final Color color;
  final VoidCallback onTap;

  const _QuickActionCard({
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.color,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.only(bottom: 12),
      child: ListTile(
        leading: CircleAvatar(backgroundColor: color.withAlpha(40), child: Icon(icon, color: color)),
        title: Text(title),
        subtitle: Text(subtitle),
        trailing: const Icon(Icons.chevron_right),
        onTap: onTap,
      ),
    );
  }
}
