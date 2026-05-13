import 'package:flutter_test/flutter_test.dart';

import 'package:alpha_cabinet/main.dart';

void main() {
  testWidgets('App launches smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(const AlphaCabinetApp());
    expect(find.text('Alpha-Cabinet'), findsWidgets);
  });
}
