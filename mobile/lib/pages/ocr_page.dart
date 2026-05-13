import 'package:flutter/material.dart';

class OCRPage extends StatelessWidget {
  const OCRPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('截图导入')),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(32),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(Icons.camera_alt_outlined, size: 80, color: Colors.grey[600]),
              const SizedBox(height: 24),
              Text('上传持仓截图', style: Theme.of(context).textTheme.titleLarge),
              const SizedBox(height: 8),
              Text('AI 自动识别并导入资产数据', style: TextStyle(color: Colors.grey[500])),
              const SizedBox(height: 32),
              SizedBox(
                width: double.infinity,
                child: OutlinedButton.icon(
                  onPressed: () {
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(content: Text('截图识别功能即将上线')),
                    );
                  },
                  icon: const Icon(Icons.photo_library),
                  label: const Text('从相册选择'),
                  style: OutlinedButton.styleFrom(padding: const EdgeInsets.all(16)),
                ),
              ),
              const SizedBox(height: 16),
              SizedBox(
                width: double.infinity,
                child: FilledButton.icon(
                  onPressed: () {
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(content: Text('截图识别功能即将上线')),
                    );
                  },
                  icon: const Icon(Icons.camera_alt),
                  label: const Text('拍照'),
                  style: FilledButton.styleFrom(padding: const EdgeInsets.all(16)),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
