import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';

import '../models/expense.dart';
import '../theme/app_theme.dart';

class ChartSliceItem {
  final String label;
  final double amount;
  final Color color;
  final IconData? icon;

  const ChartSliceItem({
    required this.label,
    required this.amount,
    required this.color,
    this.icon,
  });
}

class ExpenseChart extends StatelessWidget {
  const ExpenseChart({
    super.key,
    this.totals,
    this.items,
    this.emptyTitle = 'Belum ada data grafik',
    this.emptySubtitle = 'Catat transaksi untuk melihat sebaran kategori',
    this.centerLabel = 'TOTAL',
  });

  factory ExpenseChart.fromExpenseCategories({
    Key? key,
    required Map<ExpenseCategory, double> totals,
    String centerLabel = 'PENGELUARAN',
  }) {
    return ExpenseChart(
      key: key,
      items: totals.entries
          .map(
            (e) => ChartSliceItem(
              label: e.key.label,
              amount: e.value,
              color: e.key.color,
              icon: e.key.icon,
            ),
          )
          .toList(),
      emptyTitle: 'Belum ada pengeluaran',
      emptySubtitle: 'Catat pengeluaran untuk melihat sebaran kategori',
      centerLabel: centerLabel,
    );
  }

  factory ExpenseChart.fromIncomeCategories({
    Key? key,
    required Map<IncomeCategory, double> totals,
    String centerLabel = 'PEMASUKAN',
  }) {
    return ExpenseChart(
      key: key,
      items: totals.entries
          .map(
            (e) => ChartSliceItem(
              label: e.key.label,
              amount: e.value,
              color: e.key.color,
              icon: e.key.icon,
            ),
          )
          .toList(),
      emptyTitle: 'Belum ada pemasukan',
      emptySubtitle: 'Catat pemasukan untuk melihat sebaran sumber pendapatan',
      centerLabel: centerLabel,
    );
  }

  final Map<ExpenseCategory, double>? totals;
  final List<ChartSliceItem>? items;
  final String emptyTitle;
  final String emptySubtitle;
  final String centerLabel;

  List<ChartSliceItem> get _effectiveItems {
    if (items != null) {
      return items!.where((item) => item.amount > 0).toList();
    }
    if (totals != null) {
      return totals!.entries
          .where((e) => e.value > 0)
          .map(
            (e) => ChartSliceItem(
              label: e.key.label,
              amount: e.value,
              color: e.key.color,
              icon: e.key.icon,
            ),
          )
          .toList();
    }
    return [];
  }

  @override
  Widget build(BuildContext context) {
    final effectiveList = _effectiveItems;
    if (effectiveList.isEmpty) {
      return Container(
        width: double.infinity,
        padding: const EdgeInsets.symmetric(vertical: 36, horizontal: 20),
        decoration: BoxDecoration(
          color: AppTheme.cardColorElevated.withAlpha(80),
          borderRadius: BorderRadius.circular(20),
          border: Border.all(color: AppTheme.cardBorder),
        ),
        child: Column(
          children: [
            Container(
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: AppTheme.primary.withAlpha(25),
                shape: BoxShape.circle,
              ),
              child: const Icon(
                Icons.pie_chart_outline_rounded,
                color: AppTheme.primaryLight,
                size: 28,
              ),
            ),
            const SizedBox(height: 12),
            Text(
              emptyTitle,
              style: const TextStyle(
                color: AppTheme.textPrimary,
                fontWeight: FontWeight.w600,
                fontSize: 14,
              ),
            ),
            const SizedBox(height: 4),
            Text(
              emptySubtitle,
              textAlign: TextAlign.center,
              style: const TextStyle(color: AppTheme.textMuted, fontSize: 12),
            ),
          ],
        ),
      );
    }

    final totalAmount = effectiveList.fold<double>(
      0,
      (sum, item) => sum + item.amount,
    );
    final sortedEntries = List<ChartSliceItem>.from(effectiveList)
      ..sort((a, b) => b.amount.compareTo(a.amount));

    return Column(
      children: [
        SizedBox(
          height: 200,
          child: Stack(
            alignment: Alignment.center,
            children: [
              PieChart(
                PieChartData(
                  sectionsSpace: 4,
                  centerSpaceRadius: 58,
                  startDegreeOffset: -90,
                  sections: sortedEntries.map((item) {
                    return PieChartSectionData(
                      value: item.amount,
                      color: item.color,
                      showTitle: false,
                      radius: 26,
                    );
                  }).toList(),
                ),
              ),
              Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    centerLabel,
                    style: const TextStyle(
                      color: AppTheme.textMuted,
                      fontSize: 10,
                      fontWeight: FontWeight.w700,
                      letterSpacing: 1.2,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    AppTheme.formatCurrency(totalAmount),
                    style: const TextStyle(
                      color: AppTheme.textPrimary,
                      fontSize: 14,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ],
              ),
            ],
          ),
        ),
        const SizedBox(height: 20),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: sortedEntries.map((item) {
            final percentage = totalAmount == 0
                ? 0
                : (item.amount / totalAmount) * 100;

            return Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
              decoration: BoxDecoration(
                color: AppTheme.cardColorElevated,
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: AppTheme.cardBorder),
              ),
              child: Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Container(
                    width: 8,
                    height: 8,
                    decoration: BoxDecoration(
                      color: item.color,
                      shape: BoxShape.circle,
                    ),
                  ),
                  const SizedBox(width: 8),
                  Text(
                    item.label,
                    style: const TextStyle(
                      color: AppTheme.textSecondary,
                      fontSize: 12,
                      fontWeight: FontWeight.w500,
                    ),
                  ),
                  const SizedBox(width: 6),
                  Container(
                    padding: const EdgeInsets.symmetric(
                      horizontal: 6,
                      vertical: 2,
                    ),
                    decoration: BoxDecoration(
                      color: item.color.withAlpha(35),
                      borderRadius: BorderRadius.circular(6),
                    ),
                    child: Text(
                      '${percentage.toStringAsFixed(0)}%',
                      style: TextStyle(
                        color: item.color,
                        fontSize: 11,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ),
                ],
              ),
            );
          }).toList(),
        ),
      ],
    );
  }
}
