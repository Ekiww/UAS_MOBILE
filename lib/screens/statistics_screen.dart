import 'package:flutter/material.dart';

import '../models/expense.dart';
import '../services/expense_service.dart';
import '../theme/app_theme.dart';
import '../widgets/expense_chart.dart';
import '../widgets/set_limit_dialog.dart';

class StatisticsScreen extends StatefulWidget {
  const StatisticsScreen({super.key});

  @override
  State<StatisticsScreen> createState() => _StatisticsScreenState();
}

class _StatisticsScreenState extends State<StatisticsScreen> {
  TransactionType _selectedType = TransactionType.expense;

  void _openSetLimitDialog(BuildContext context) {
    showDialog(
      context: context,
      builder: (_) => const SetLimitDialog(),
    );
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: ExpenseService.instance,
      builder: (context, _) => _buildContent(context, ExpenseService.instance),
    );
  }

  Widget _buildContent(BuildContext context, ExpenseService expenseService) {
    final activeRangeLabel = expenseService.activeRangeLabel;
    final filterType = expenseService.filterType;

    final totalExpense = expenseService.totalExpenseForActiveRange;
    final totalIncome = expenseService.totalIncomeForActiveRange;
    final netBalance = expenseService.netBalanceForActiveRange;

    final expenseTotals = expenseService.categoryTotals;
    final incomeTotals = expenseService.incomeCategoryTotals;

    final expenseTransactions = expenseService.filteredTransactions
        .where((e) => e.isExpense)
        .toList();
    final incomeTransactions = expenseService.filteredTransactions
        .where((e) => e.isIncome)
        .toList();

    return Scaffold(
      backgroundColor: AppTheme.bgCanvas,
      appBar: AppBar(
        backgroundColor: AppTheme.bgCanvas,
        title: const Text('Statistik Keuangan'),
      ),
      body: RefreshIndicator(
        color: AppTheme.primaryLight,
        backgroundColor: AppTheme.cardColorElevated,
        onRefresh: expenseService.refreshTransactions,
        child: ListView(
          padding: const EdgeInsets.fromLTRB(20, 8, 20, 40),
          children: [
            // Segmented Switch: Pengeluaran vs Pemasukan
            Container(
              padding: const EdgeInsets.all(4),
              decoration: BoxDecoration(
                color: AppTheme.cardColorElevated,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: AppTheme.cardBorder),
              ),
              child: Row(
                children: [
                  Expanded(
                    child: InkWell(
                      onTap: () {
                        setState(() {
                          _selectedType = TransactionType.expense;
                        });
                      },
                      borderRadius: BorderRadius.circular(12),
                      child: AnimatedContainer(
                        duration: const Duration(milliseconds: 200),
                        padding: const EdgeInsets.symmetric(vertical: 10),
                        decoration: BoxDecoration(
                          color: _selectedType == TransactionType.expense
                              ? AppTheme.rose.withAlpha(40)
                              : Colors.transparent,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: _selectedType == TransactionType.expense
                                ? AppTheme.rose.withAlpha(90)
                                : Colors.transparent,
                          ),
                        ),
                        child: Row(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(
                              Icons.arrow_outward_rounded,
                              size: 16,
                              color: _selectedType == TransactionType.expense
                                  ? AppTheme.rose
                                  : AppTheme.textMuted,
                            ),
                            const SizedBox(width: 8),
                            Text(
                              'Pengeluaran',
                              style: TextStyle(
                                color: _selectedType == TransactionType.expense
                                    ? Colors.white
                                    : AppTheme.textMuted,
                                fontWeight: FontWeight.bold,
                                fontSize: 13,
                              ),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 4),
                  Expanded(
                    child: InkWell(
                      onTap: () {
                        setState(() {
                          _selectedType = TransactionType.income;
                        });
                      },
                      borderRadius: BorderRadius.circular(12),
                      child: AnimatedContainer(
                        duration: const Duration(milliseconds: 200),
                        padding: const EdgeInsets.symmetric(vertical: 10),
                        decoration: BoxDecoration(
                          color: _selectedType == TransactionType.income
                              ? AppTheme.emerald.withAlpha(40)
                              : Colors.transparent,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: _selectedType == TransactionType.income
                                ? AppTheme.emerald.withAlpha(90)
                                : Colors.transparent,
                          ),
                        ),
                        child: Row(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(
                              Icons.arrow_downward_rounded,
                              size: 16,
                              color: _selectedType == TransactionType.income
                                  ? AppTheme.emerald
                                  : AppTheme.textMuted,
                            ),
                            const SizedBox(width: 8),
                            Text(
                              'Pemasukan',
                              style: TextStyle(
                                color: _selectedType == TransactionType.income
                                    ? Colors.white
                                    : AppTheme.textMuted,
                                fontWeight: FontWeight.bold,
                                fontSize: 13,
                              ),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),

            // Period Filter Chips
            SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              child: Row(
                children: ExpenseFilterType.values.map((type) {
                  final selected = filterType == type;
                  return Padding(
                    padding: const EdgeInsets.only(right: 8),
                    child: InkWell(
                      onTap: () async {
                        if (type == ExpenseFilterType.custom) {
                          final range = await showDateRangePicker(
                            context: context,
                            firstDate: DateTime(2020),
                            lastDate: DateTime(2100),
                            initialDateRange: expenseService.activeRange,
                            builder: (context, child) {
                              return Theme(
                                data: Theme.of(context).copyWith(
                                  colorScheme: const ColorScheme.dark(
                                    primary: AppTheme.primary,
                                    surface: AppTheme.cardColor,
                                    onSurface: AppTheme.textPrimary,
                                  ),
                                ),
                                child: child!,
                              );
                            },
                          );

                          if (range != null) {
                            expenseService.setFilter(type, range: range);
                          }
                          return;
                        }

                        expenseService.setFilter(type);
                      },
                      borderRadius: BorderRadius.circular(12),
                      child: AnimatedContainer(
                        duration: const Duration(milliseconds: 180),
                        padding: const EdgeInsets.symmetric(
                          horizontal: 14,
                          vertical: 7,
                        ),
                        decoration: BoxDecoration(
                          color: selected
                              ? AppTheme.primary.withAlpha(45)
                              : AppTheme.cardColorElevated,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: selected
                                ? AppTheme.primaryLight
                                : AppTheme.cardBorder,
                            width: selected ? 1.5 : 1,
                          ),
                        ),
                        child: Text(
                          _getFilterLabel(type, activeRangeLabel),
                          style: TextStyle(
                            color: selected
                                ? AppTheme.primaryLight
                                : AppTheme.textSecondary,
                            fontWeight:
                                selected ? FontWeight.bold : FontWeight.w500,
                            fontSize: 12,
                          ),
                        ),
                      ),
                    ),
                  );
                }).toList(),
              ),
            ),
            const SizedBox(height: 16),

            // Financial Summary Card (Cashflow Overview)
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: AppTheme.cardColor,
                borderRadius: BorderRadius.circular(20),
                border: Border.all(color: AppTheme.cardBorder),
              ),
              child: Column(
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      const Text(
                        'RINGKASAN ARUS KAS',
                        style: TextStyle(
                          color: AppTheme.textMuted,
                          fontSize: 10,
                          fontWeight: FontWeight.w700,
                          letterSpacing: 1.1,
                        ),
                      ),
                      Container(
                        padding: const EdgeInsets.symmetric(
                          horizontal: 8,
                          vertical: 3,
                        ),
                        decoration: BoxDecoration(
                          color: (netBalance >= 0
                                  ? AppTheme.emerald
                                  : AppTheme.rose)
                              .withAlpha(25),
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(
                            color: (netBalance >= 0
                                    ? AppTheme.emerald
                                    : AppTheme.rose)
                                .withAlpha(60),
                          ),
                        ),
                        child: Text(
                          netBalance >= 0 ? 'Surplus' : 'Defisit',
                          style: TextStyle(
                            color: netBalance >= 0
                                ? AppTheme.emerald
                                : AppTheme.rose,
                            fontSize: 10,
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 12),
                  Row(
                    children: [
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Row(
                              children: [
                                Icon(
                                  Icons.arrow_downward_rounded,
                                  size: 13,
                                  color: AppTheme.emerald,
                                ),
                                SizedBox(width: 4),
                                Text(
                                  'Pemasukan',
                                  style: TextStyle(
                                    color: AppTheme.textMuted,
                                    fontSize: 11,
                                  ),
                                ),
                              ],
                            ),
                            const SizedBox(height: 4),
                            Text(
                              AppTheme.formatCurrency(totalIncome),
                              style: const TextStyle(
                                color: AppTheme.emerald,
                                fontWeight: FontWeight.bold,
                                fontSize: 13,
                              ),
                            ),
                          ],
                        ),
                      ),
                      Container(
                        width: 1,
                        height: 32,
                        color: AppTheme.cardBorder,
                      ),
                      Expanded(
                        child: Padding(
                          padding: const EdgeInsets.only(left: 12),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Row(
                                children: [
                                  Icon(
                                    Icons.arrow_outward_rounded,
                                    size: 13,
                                    color: AppTheme.rose,
                                  ),
                                  SizedBox(width: 4),
                                  Text(
                                    'Pengeluaran',
                                    style: TextStyle(
                                      color: AppTheme.textMuted,
                                      fontSize: 11,
                                    ),
                                  ),
                                ],
                              ),
                              const SizedBox(height: 4),
                              Text(
                                AppTheme.formatCurrency(totalExpense),
                                style: const TextStyle(
                                  color: AppTheme.rose,
                                  fontWeight: FontWeight.bold,
                                  fontSize: 13,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ),
                      Container(
                        width: 1,
                        height: 32,
                        color: AppTheme.cardBorder,
                      ),
                      Expanded(
                        child: Padding(
                          padding: const EdgeInsets.only(left: 12),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                'Sisa Saldo',
                                style: TextStyle(
                                  color: AppTheme.textMuted,
                                  fontSize: 11,
                                ),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                AppTheme.formatCurrency(netBalance),
                                style: TextStyle(
                                  color: netBalance >= 0
                                      ? AppTheme.textPrimary
                                      : AppTheme.rose,
                                  fontWeight: FontWeight.bold,
                                  fontSize: 13,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),

            // Content according to selected type
            if (_selectedType == TransactionType.expense) ...[
              // Budget Limit Progress Card
              _buildSpendingLimitCard(context, expenseService),
              const SizedBox(height: 16),

              // Expense Hero Card
              _buildHeroCard(
                title: 'TOTAL PENGELUARAN',
                amount: totalExpense,
                activeRangeLabel: activeRangeLabel,
                transactionCount: expenseTransactions.length,
                categoryCount: expenseTotals.length,
                accentColor: AppTheme.rose,
              ),
              const SizedBox(height: 16),

              // Top Category Highlight
              if (expenseTotals.isNotEmpty)
                _buildTopCategoryCard(
                  title: 'PENGELUARAN TERBESAR',
                  entries: expenseTotals.entries
                      .map((e) => _CategoryDisplayItem(
                            label: e.key.label,
                            amount: e.value,
                            icon: e.key.icon,
                            color: e.key.color,
                          ))
                      .toList(),
                  totalAmount: totalExpense,
                ),
              if (expenseTotals.isNotEmpty) const SizedBox(height: 18),

              // Donut Chart Container
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: AppTheme.cardColor,
                  borderRadius: BorderRadius.circular(24),
                  border: Border.all(color: AppTheme.cardBorder),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Row(
                      children: [
                        Icon(
                          Icons.pie_chart_rounded,
                          color: AppTheme.rose,
                          size: 20,
                        ),
                        SizedBox(width: 8),
                        Text(
                          'Proporsi Pengeluaran',
                          style: TextStyle(
                            color: AppTheme.textPrimary,
                            fontWeight: FontWeight.bold,
                            fontSize: 16,
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Perbandingan persentase setiap kategori pengeluaran',
                      style: TextStyle(color: AppTheme.textMuted, fontSize: 12),
                    ),
                    const SizedBox(height: 18),
                    ExpenseChart.fromExpenseCategories(
                      totals: expenseTotals,
                      centerLabel: 'PENGELUARAN',
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 22),

              // Category Breakdown Header
              const Text(
                'Rincian per Kategori Pengeluaran',
                style: TextStyle(
                  color: AppTheme.textPrimary,
                  fontWeight: FontWeight.bold,
                  fontSize: 17,
                ),
              ),
              const SizedBox(height: 10),

              // Category List
              if (expenseTotals.isEmpty)
                _buildEmptyState(
                  'Belum ada transaksi pengeluaran pada periode ini.',
                )
              else
                ..._buildCategoryList(
                  expenseTotals.entries
                      .map((e) => _CategoryDisplayItem(
                            label: e.key.label,
                            amount: e.value,
                            icon: e.key.icon,
                            color: e.key.color,
                          ))
                      .toList(),
                  totalExpense,
                ),
            ] else ...[
              // Income Hero Card
              _buildHeroCard(
                title: 'TOTAL PEMASUKAN',
                amount: totalIncome,
                activeRangeLabel: activeRangeLabel,
                transactionCount: incomeTransactions.length,
                categoryCount: incomeTotals.length,
                accentColor: AppTheme.emerald,
              ),
              const SizedBox(height: 16),

              // Top Income Source Highlight
              if (incomeTotals.isNotEmpty)
                _buildTopCategoryCard(
                  title: 'SUMBER PEMASUKAN TERBESAR',
                  entries: incomeTotals.entries
                      .map((e) => _CategoryDisplayItem(
                            label: e.key.label,
                            amount: e.value,
                            icon: e.key.icon,
                            color: e.key.color,
                          ))
                      .toList(),
                  totalAmount: totalIncome,
                ),
              if (incomeTotals.isNotEmpty) const SizedBox(height: 18),

              // Donut Chart Container
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: AppTheme.cardColor,
                  borderRadius: BorderRadius.circular(24),
                  border: Border.all(color: AppTheme.cardBorder),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Row(
                      children: [
                        Icon(
                          Icons.pie_chart_rounded,
                          color: AppTheme.emerald,
                          size: 20,
                        ),
                        SizedBox(width: 8),
                        Text(
                          'Proporsi Pemasukan',
                          style: TextStyle(
                            color: AppTheme.textPrimary,
                            fontWeight: FontWeight.bold,
                            fontSize: 16,
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Perbandingan persentase setiap sumber pendapatan',
                      style: TextStyle(color: AppTheme.textMuted, fontSize: 12),
                    ),
                    const SizedBox(height: 18),
                    ExpenseChart.fromIncomeCategories(
                      totals: incomeTotals,
                      centerLabel: 'PEMASUKAN',
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 22),

              // Category Breakdown Header
              const Text(
                'Rincian per Sumber Pemasukan',
                style: TextStyle(
                  color: AppTheme.textPrimary,
                  fontWeight: FontWeight.bold,
                  fontSize: 17,
                ),
              ),
              const SizedBox(height: 10),

              // Income Category List
              if (incomeTotals.isEmpty)
                _buildEmptyState(
                  'Belum ada data pemasukan pada periode ini.',
                )
              else
                ..._buildCategoryList(
                  incomeTotals.entries
                      .map((e) => _CategoryDisplayItem(
                            label: e.key.label,
                            amount: e.value,
                            icon: e.key.icon,
                            color: e.key.color,
                          ))
                      .toList(),
                  totalIncome,
                ),
            ],
          ],
        ),
      ),
    );
  }

  Widget _buildSpendingLimitCard(
    BuildContext context,
    ExpenseService expenseService,
  ) {
    final limit = expenseService.monthlySpendingLimit;
    final spent = expenseService.totalThisMonthExpense;
    final percent = expenseService.spendingLimitPercentage;
    final ratio = expenseService.spendingLimitRatio;
    final isExceeded = expenseService.isExceedingSpendingLimit;
    final isNearLimit = expenseService.isNearSpendingLimit;
    final remaining = expenseService.remainingBudget;

    Color progressColor = AppTheme.emerald;
    if (isExceeded) {
      progressColor = AppTheme.rose;
    } else if (isNearLimit) {
      progressColor = AppTheme.amber;
    }

    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: AppTheme.cardColor,
        borderRadius: BorderRadius.circular(20),
        border: Border.all(
          color: isExceeded
              ? AppTheme.rose.withAlpha(90)
              : (isNearLimit
                  ? AppTheme.amber.withAlpha(90)
                  : AppTheme.cardBorder),
          width: (isExceeded || isNearLimit) ? 1.5 : 1,
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Row(
                children: [
                  Icon(Icons.speed_rounded, size: 18, color: progressColor),
                  const SizedBox(width: 8),
                  const Text(
                    'Limit Pengeluaran Bulanan',
                    style: TextStyle(
                      color: AppTheme.textPrimary,
                      fontWeight: FontWeight.bold,
                      fontSize: 14,
                    ),
                  ),
                ],
              ),
              InkWell(
                onTap: () => _openSetLimitDialog(context),
                borderRadius: BorderRadius.circular(8),
                child: Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 8,
                    vertical: 4,
                  ),
                  decoration: BoxDecoration(
                    color: AppTheme.cardColorElevated,
                    borderRadius: BorderRadius.circular(8),
                    border: Border.all(color: AppTheme.cardBorder),
                  ),
                  child: const Row(
                    children: [
                      Icon(
                        Icons.edit_rounded,
                        size: 13,
                        color: AppTheme.primaryLight,
                      ),
                      SizedBox(width: 4),
                      Text(
                        'Atur Limit',
                        style: TextStyle(
                          color: AppTheme.primaryLight,
                          fontSize: 11,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'Terpakai: ${AppTheme.formatCurrency(spent)}',
                    style: const TextStyle(
                      color: AppTheme.textPrimary,
                      fontSize: 13,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    limit > 0
                        ? (isExceeded
                            ? 'Melebihi limit ${AppTheme.formatCurrency(remaining.abs())}'
                            : 'Sisa kuota: ${AppTheme.formatCurrency(remaining)}')
                        : 'Belum menetapkan batas anggaran',
                    style: TextStyle(
                      color: isExceeded
                          ? AppTheme.rose
                          : (isNearLimit
                              ? AppTheme.amber
                              : AppTheme.textSecondary),
                      fontSize: 12,
                      fontWeight:
                          isExceeded ? FontWeight.bold : FontWeight.w500,
                    ),
                  ),
                ],
              ),
              if (limit > 0)
                Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 8,
                    vertical: 3,
                  ),
                  decoration: BoxDecoration(
                    color: progressColor.withAlpha(25),
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Text(
                    '${percent.toStringAsFixed(0)}%',
                    style: TextStyle(
                      color: progressColor,
                      fontSize: 12,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
                ),
            ],
          ),
          const SizedBox(height: 10),
          ClipRRect(
            borderRadius: BorderRadius.circular(8),
            child: LinearProgressIndicator(
              value: limit > 0 ? ratio : 0.0,
              minHeight: 7,
              backgroundColor: AppTheme.cardColorElevated,
              valueColor: AlwaysStoppedAnimation<Color>(progressColor),
            ),
          ),
          if (isExceeded || isNearLimit) ...[
            const SizedBox(height: 10),
            Row(
              children: [
                Icon(
                  isExceeded
                      ? Icons.warning_amber_rounded
                      : Icons.info_outline_rounded,
                  size: 14,
                  color: isExceeded ? AppTheme.rose : AppTheme.amber,
                ),
                const SizedBox(width: 6),
                Expanded(
                  child: Text(
                    isExceeded
                        ? 'Pengeluaran bulan ini sudah melebihi batas limit!'
                        : 'Pengeluaran sudah mencapai 70% dari limit bulanan.',
                    style: TextStyle(
                      color: isExceeded ? AppTheme.rose : AppTheme.amber,
                      fontSize: 11,
                      fontWeight: FontWeight.w500,
                    ),
                  ),
                ),
              ],
            ),
          ],
        ],
      ),
    );
  }

  Widget _buildHeroCard({
    required String title,
    required double amount,
    required String activeRangeLabel,
    required int transactionCount,
    required int categoryCount,
    required Color accentColor,
  }) {
    final avgPerTransaction =
        transactionCount > 0 ? (amount / transactionCount) : 0.0;

    return Container(
      padding: const EdgeInsets.all(22),
      decoration: BoxDecoration(
        gradient: AppTheme.cardHighlightGradient,
        color: AppTheme.cardColor,
        borderRadius: BorderRadius.circular(24),
        border: Border.all(color: AppTheme.cardBorder),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                title,
                style: const TextStyle(
                  color: AppTheme.textMuted,
                  fontSize: 11,
                  fontWeight: FontWeight.w700,
                  letterSpacing: 1.1,
                ),
              ),
              Container(
                padding: const EdgeInsets.symmetric(
                  horizontal: 10,
                  vertical: 4,
                ),
                decoration: BoxDecoration(
                  color: accentColor.withAlpha(25),
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(
                    color: accentColor.withAlpha(70),
                  ),
                ),
                child: Text(
                  activeRangeLabel,
                  style: TextStyle(
                    color: accentColor,
                    fontSize: 11,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            AppTheme.formatCurrency(amount),
            style: const TextStyle(
              color: AppTheme.textPrimary,
              fontWeight: FontWeight.w800,
              fontSize: 32,
              letterSpacing: -0.5,
            ),
          ),
          const SizedBox(height: 18),
          Row(
            children: [
              Expanded(
                child: Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 10,
                  ),
                  decoration: BoxDecoration(
                    color: AppTheme.cardColorElevated,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: AppTheme.cardBorder),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Rata-rata/Transaksi',
                        style: TextStyle(
                          color: AppTheme.textMuted,
                          fontSize: 11,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        AppTheme.formatCurrency(avgPerTransaction),
                        style: const TextStyle(
                          color: AppTheme.textPrimary,
                          fontWeight: FontWeight.bold,
                          fontSize: 13,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 10,
                  ),
                  decoration: BoxDecoration(
                    color: AppTheme.cardColorElevated,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: AppTheme.cardBorder),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Kategori Aktif',
                        style: TextStyle(
                          color: AppTheme.textMuted,
                          fontSize: 11,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        '$categoryCount Kategori',
                        style: const TextStyle(
                          color: AppTheme.textPrimary,
                          fontWeight: FontWeight.bold,
                          fontSize: 13,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildTopCategoryCard({
    required String title,
    required List<_CategoryDisplayItem> entries,
    required double totalAmount,
  }) {
    if (entries.isEmpty) return const SizedBox.shrink();

    final sorted = List<_CategoryDisplayItem>.from(entries)
      ..sort((a, b) => b.amount.compareTo(a.amount));
    final top = sorted.first;

    final percent = totalAmount > 0 ? (top.amount / totalAmount) * 100 : 0.0;

    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: top.color.withAlpha(20),
        borderRadius: BorderRadius.circular(20),
        border: Border.all(
          color: top.color.withAlpha(80),
        ),
      ),
      child: Row(
        children: [
          Container(
            width: 44,
            height: 44,
            decoration: BoxDecoration(
              color: top.color.withAlpha(40),
              borderRadius: BorderRadius.circular(14),
            ),
            child: Icon(top.icon, color: top.color, size: 22),
          ),
          const SizedBox(width: 14),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  title,
                  style: const TextStyle(
                    color: AppTheme.textMuted,
                    fontSize: 10,
                    fontWeight: FontWeight.w700,
                    letterSpacing: 1.1,
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  top.label,
                  style: const TextStyle(
                    color: Colors.white,
                    fontSize: 15,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ],
            ),
          ),
          Column(
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              Text(
                AppTheme.formatCurrency(top.amount),
                style: const TextStyle(
                  color: Colors.white,
                  fontWeight: FontWeight.bold,
                  fontSize: 14,
                ),
              ),
              const SizedBox(height: 2),
              Text(
                '${percent.toStringAsFixed(0)}% dari total',
                style: TextStyle(
                  color: top.color,
                  fontSize: 11,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildCategoryProgressRow(
    _CategoryDisplayItem item,
    double totalAmount,
  ) {
    final percentage =
        totalAmount == 0 ? 0.0 : (item.amount / totalAmount) * 100;
    final progressValue =
        totalAmount == 0 ? 0.0 : (item.amount / totalAmount).clamp(0.0, 1.0);

    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppTheme.cardColor,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.cardBorder),
      ),
      child: Column(
        children: [
          Row(
            children: [
              Container(
                width: 38,
                height: 38,
                decoration: BoxDecoration(
                  color: item.color.withAlpha(35),
                  borderRadius: BorderRadius.circular(12),
                ),
                child: Icon(item.icon, color: item.color, size: 19),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Text(
                  item.label,
                  style: const TextStyle(
                    color: AppTheme.textPrimary,
                    fontWeight: FontWeight.w600,
                    fontSize: 14,
                  ),
                ),
              ),
              Text(
                AppTheme.formatCurrency(item.amount),
                style: const TextStyle(
                  color: Colors.white,
                  fontWeight: FontWeight.bold,
                  fontSize: 14,
                ),
              ),
              const SizedBox(width: 8),
              Container(
                padding: const EdgeInsets.symmetric(
                  horizontal: 7,
                  vertical: 3,
                ),
                decoration: BoxDecoration(
                  color: item.color.withAlpha(35),
                  borderRadius: BorderRadius.circular(8),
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
          const SizedBox(height: 10),
          ClipRRect(
            borderRadius: BorderRadius.circular(6),
            child: LinearProgressIndicator(
              value: progressValue,
              minHeight: 5,
              backgroundColor: AppTheme.cardColorElevated,
              valueColor: AlwaysStoppedAnimation<Color>(item.color),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildEmptyState(String message) {
    return Container(
      padding: const EdgeInsets.all(28),
      decoration: BoxDecoration(
        color: AppTheme.cardColor,
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: AppTheme.cardBorder),
      ),
      child: Center(
        child: Text(
          message,
          style: const TextStyle(color: AppTheme.textMuted, fontSize: 13),
        ),
      ),
    );
  }

  List<Widget> _buildCategoryList(
    List<_CategoryDisplayItem> items,
    double totalAmount,
  ) {
    final sorted = List<_CategoryDisplayItem>.from(items)
      ..sort((a, b) => b.amount.compareTo(a.amount));
    return sorted.map((item) => _buildCategoryProgressRow(item, totalAmount)).toList();
  }

  String _getFilterLabel(ExpenseFilterType type, String activeLabel) {
    switch (type) {
      case ExpenseFilterType.today:
        return 'Hari ini';
      case ExpenseFilterType.last7Days:
        return '7 hari';
      case ExpenseFilterType.thisMonth:
        return 'Bulan ini';
      case ExpenseFilterType.custom:
        return 'Rentang: $activeLabel';
    }
  }
}

class _CategoryDisplayItem {
  final String label;
  final double amount;
  final IconData icon;
  final Color color;

  const _CategoryDisplayItem({
    required this.label,
    required this.amount,
    required this.icon,
    required this.color,
  });
}
