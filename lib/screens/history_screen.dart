import 'package:flutter/material.dart';

import '../models/expense.dart';
import '../services/expense_service.dart';
import '../theme/app_theme.dart';
import '../widgets/add_expense_sheet.dart';

class HistoryScreen extends StatefulWidget {
  const HistoryScreen({super.key});

  @override
  State<HistoryScreen> createState() => _HistoryScreenState();
}

class _HistoryScreenState extends State<HistoryScreen> {
  final TextEditingController _searchController = TextEditingController();
  String _searchQuery = '';

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  String _labelForFilter(ExpenseFilterType type) {
    switch (type) {
      case ExpenseFilterType.today:
        return 'Hari ini';
      case ExpenseFilterType.last7Days:
        return '7 hari';
      case ExpenseFilterType.thisMonth:
        return 'Bulan ini';
      case ExpenseFilterType.custom:
        return 'Kustom';
    }
  }

  void _showDetailBottomSheet(BuildContext context, Expense expense) {
    final isIncome = expense.isIncome;
    final color = expense.categoryColor;

    showModalBottomSheet(
      context: context,
      backgroundColor: Colors.transparent,
      builder: (ctx) {
        return Container(
          padding: const EdgeInsets.fromLTRB(24, 12, 24, 30),
          decoration: const BoxDecoration(
            color: AppTheme.bgSurface,
            borderRadius: BorderRadius.vertical(top: Radius.circular(28)),
            border: Border(
              top: BorderSide(color: AppTheme.cardBorder, width: 1.5),
            ),
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Center(
                child: Container(
                  width: 40,
                  height: 4,
                  margin: const EdgeInsets.only(bottom: 20),
                  decoration: BoxDecoration(
                    color: Colors.white24,
                    borderRadius: BorderRadius.circular(10),
                  ),
                ),
              ),
              Row(
                children: [
                  Container(
                    width: 52,
                    height: 52,
                    decoration: BoxDecoration(
                      color: color.withAlpha(35),
                      borderRadius: BorderRadius.circular(16),
                    ),
                    child: Icon(
                      expense.categoryIcon,
                      color: color,
                      size: 26,
                    ),
                  ),
                  const SizedBox(width: 16),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          expense.name,
                          style: const TextStyle(
                            fontSize: 18,
                            fontWeight: FontWeight.bold,
                            color: AppTheme.textPrimary,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Row(
                          children: [
                            Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 8,
                                vertical: 3,
                              ),
                              decoration: BoxDecoration(
                                color: (isIncome
                                        ? AppTheme.emerald
                                        : AppTheme.rose)
                                    .withAlpha(30),
                                borderRadius: BorderRadius.circular(8),
                              ),
                              child: Text(
                                isIncome ? 'Pemasukan' : 'Pengeluaran',
                                style: TextStyle(
                                  color: isIncome
                                      ? AppTheme.emerald
                                      : AppTheme.rose,
                                  fontSize: 11,
                                  fontWeight: FontWeight.w700,
                                ),
                              ),
                            ),
                            const SizedBox(width: 6),
                            Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 8,
                                vertical: 3,
                              ),
                              decoration: BoxDecoration(
                                color: color.withAlpha(30),
                                borderRadius: BorderRadius.circular(8),
                              ),
                              child: Text(
                                expense.categoryLabel,
                                style: TextStyle(
                                  color: color,
                                  fontSize: 11,
                                  fontWeight: FontWeight.w600,
                                ),
                              ),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),
                  Text(
                    isIncome
                        ? '+${AppTheme.formatCurrency(expense.amount)}'
                        : '-${AppTheme.formatCurrency(expense.amount)}',
                    style: TextStyle(
                      color: isIncome ? AppTheme.emerald : AppTheme.rose,
                      fontSize: 18,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 24),
              Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: AppTheme.cardColorElevated,
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(color: AppTheme.cardBorder),
                ),
                child: Column(
                  children: [
                    _buildDetailRow(
                      Icons.calendar_today_rounded,
                      'Tanggal',
                      AppTheme.formatDate(
                        expense.date,
                        'EEEE, dd MMMM yyyy',
                      ),
                    ),
                    const Divider(color: AppTheme.cardBorder, height: 24),
                    _buildDetailRow(
                      Icons.access_time_rounded,
                      'Waktu',
                      AppTheme.formatDate(expense.date, 'HH:mm WIB'),
                    ),
                    if (expense.notes != null && expense.notes!.isNotEmpty) ...[
                      const Divider(color: AppTheme.cardBorder, height: 24),
                      _buildDetailRow(
                        Icons.notes_rounded,
                        'Catatan',
                        expense.notes!,
                      ),
                    ],
                  ],
                ),
              ),
              const SizedBox(height: 24),
              SizedBox(
                width: double.infinity,
                child: FilledButton.icon(
                  onPressed: () => _openEditSheet(context, expense),
                  icon: const Icon(Icons.edit_rounded),
                  label: const Text('Edit Transaksi'),
                  style: FilledButton.styleFrom(
                    backgroundColor: AppTheme.primary,
                    foregroundColor: Colors.white,
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(16),
                    ),
                  ),
                ),
              ),
              const SizedBox(height: 10),
              SizedBox(
                width: double.infinity,
                child: OutlinedButton.icon(
                  onPressed: () {
                    Navigator.pop(ctx);
                    _confirmDelete(context, expense.id!);
                  },
                  icon: const Icon(
                    Icons.delete_outline_rounded,
                    color: AppTheme.rose,
                  ),
                  label: const Text(
                    'Hapus Transaksi',
                    style: TextStyle(color: AppTheme.rose),
                  ),
                  style: OutlinedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    side: BorderSide(color: AppTheme.rose.withAlpha(90)),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(16),
                    ),
                  ),
                ),
              ),
            ],
          ),
        );
      },
    );
  }

  Future<void> _openEditSheet(BuildContext context, Expense expense) async {
    Navigator.of(context).pop();
    await Future<void>.delayed(const Duration(milliseconds: 180));
    if (!mounted) return;

    showModalBottomSheet(
      context: this.context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (_) => AddExpenseSheet(transaction: expense),
    );
  }

  Widget _buildDetailRow(IconData icon, String label, String value) {
    return Row(
      children: [
        Icon(icon, size: 16, color: AppTheme.textMuted),
        const SizedBox(width: 10),
        Text(
          label,
          style: const TextStyle(color: AppTheme.textSecondary, fontSize: 13),
        ),
        const Spacer(),
        Flexible(
          child: Text(
            value,
            textAlign: TextAlign.end,
            style: const TextStyle(
              color: AppTheme.textPrimary,
              fontWeight: FontWeight.w600,
              fontSize: 13,
            ),
          ),
        ),
      ],
    );
  }

  Future<void> _confirmDelete(BuildContext context, int expenseId) async {
    final expense = ExpenseService.instance.allTransactions.firstWhere(
      (item) => item.id == expenseId,
      orElse: () => Expense(
        name: 'Transaksi',
        amount: 0,
        category: ExpenseCategory.lainnya,
        date: DateTime.now(),
      ),
    );

    final confirmed = await showDialog<bool>(
      context: context,
      builder: (dialogContext) {
        return AlertDialog(
          backgroundColor: AppTheme.cardColor,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(20),
            side: const BorderSide(color: AppTheme.cardBorder),
          ),
          title: const Text(
            'Hapus transaksi?',
            style: TextStyle(
              color: AppTheme.textPrimary,
              fontWeight: FontWeight.bold,
            ),
          ),
          content: Text(
            'Anda yakin ingin menghapus "${expense.name}"?',
            style: const TextStyle(color: AppTheme.textSecondary),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(dialogContext, false),
              child: const Text(
                'Batal',
                style: TextStyle(color: AppTheme.textMuted),
              ),
            ),
            FilledButton(
              onPressed: () => Navigator.pop(dialogContext, true),
              style: FilledButton.styleFrom(
                backgroundColor: AppTheme.rose,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
              ),
              child: const Text('Hapus'),
            ),
          ],
        );
      },
    );

    if (confirmed == true) {
      await ExpenseService.instance.deleteExpense(expenseId);
      if (context.mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            backgroundColor: AppTheme.cardColorElevated,
            behavior: SnackBarBehavior.floating,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(12),
            ),
            content: const Text(
              'Transaksi berhasil dihapus.',
              style: TextStyle(color: Colors.white),
            ),
          ),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: ExpenseService.instance,
      builder: (context, _) => _buildContent(context, ExpenseService.instance),
    );
  }

  Widget _buildContent(BuildContext context, ExpenseService expenseService) {
    final allFiltered = expenseService.filteredTransactions;
    final transactions = _searchQuery.isEmpty
        ? allFiltered
        : allFiltered.where((e) {
            final query = _searchQuery.toLowerCase();
            final nameMatch = e.name.toLowerCase().contains(query);
            final notesMatch = e.notes?.toLowerCase().contains(query) ?? false;
            final categoryMatch = e.categoryLabel.toLowerCase().contains(query);
            return nameMatch || notesMatch || categoryMatch;
          }).toList();

    final filterType = expenseService.filterType;
    final currentTypeFilter = expenseService.typeFilter;

    final incomeTotal = transactions
        .where((e) => e.isIncome)
        .fold<double>(0, (sum, i) => sum + i.amount);
    final expenseTotal = transactions
        .where((e) => e.isExpense)
        .fold<double>(0, (sum, i) => sum + i.amount);

    return Scaffold(
      backgroundColor: AppTheme.bgCanvas,
      appBar: AppBar(
        backgroundColor: AppTheme.bgCanvas,
        title: const Text('Riwayat Transaksi'),
      ),
      body: RefreshIndicator(
        color: AppTheme.primaryLight,
        backgroundColor: AppTheme.cardColorElevated,
        onRefresh: expenseService.refreshTransactions,
        child: ListView(
          padding: const EdgeInsets.fromLTRB(16, 4, 16, 40),
          children: [
            // Search Bar
            Container(
              decoration: BoxDecoration(
                color: AppTheme.cardColorElevated,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: AppTheme.cardBorder),
              ),
              child: TextField(
                controller: _searchController,
                onChanged: (val) {
                  setState(() {
                    _searchQuery = val.trim();
                  });
                },
                style: const TextStyle(color: Colors.white, fontSize: 14),
                decoration: InputDecoration(
                  hintText: 'Cari nama, kategori, atau catatan...',
                  hintStyle: const TextStyle(
                    color: AppTheme.textMuted,
                    fontSize: 13,
                  ),
                  prefixIcon: const Icon(
                    Icons.search_rounded,
                    color: AppTheme.textSecondary,
                    size: 20,
                  ),
                  suffixIcon: _searchQuery.isNotEmpty
                      ? IconButton(
                          icon: const Icon(
                            Icons.close_rounded,
                            size: 18,
                            color: AppTheme.textSecondary,
                          ),
                          onPressed: () {
                            _searchController.clear();
                            setState(() {
                              _searchQuery = '';
                            });
                          },
                        )
                      : null,
                  filled: false,
                  border: InputBorder.none,
                  enabledBorder: InputBorder.none,
                  focusedBorder: InputBorder.none,
                  contentPadding: const EdgeInsets.symmetric(
                    horizontal: 14,
                    vertical: 14,
                  ),
                ),
              ),
            ),
            const SizedBox(height: 14),

            // Type Filter (Semua, Pengeluaran, Pemasukan)
            Row(
              children: [
                _buildTypeFilterChip(
                  label: 'Semua',
                  selected: currentTypeFilter == TransactionTypeFilter.all,
                  onTap: () =>
                      expenseService.setTypeFilter(TransactionTypeFilter.all),
                ),
                const SizedBox(width: 8),
                _buildTypeFilterChip(
                  label: 'Pengeluaran',
                  icon: Icons.arrow_outward_rounded,
                  activeColor: AppTheme.rose,
                  selected: currentTypeFilter == TransactionTypeFilter.expense,
                  onTap: () => expenseService
                      .setTypeFilter(TransactionTypeFilter.expense),
                ),
                const SizedBox(width: 8),
                _buildTypeFilterChip(
                  label: 'Pemasukan',
                  icon: Icons.arrow_downward_rounded,
                  activeColor: AppTheme.emerald,
                  selected: currentTypeFilter == TransactionTypeFilter.income,
                  onTap: () =>
                      expenseService.setTypeFilter(TransactionTypeFilter.income),
                ),
              ],
            ),
            const SizedBox(height: 12),

            // Period Filter Chips Bar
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
                              : AppTheme.cardColor,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: selected
                                ? AppTheme.primary
                                : AppTheme.cardBorder,
                            width: selected ? 1.5 : 1,
                          ),
                        ),
                        child: Text(
                          _labelForFilter(type),
                          style: TextStyle(
                            color: selected
                                ? Colors.white
                                : AppTheme.textSecondary,
                            fontWeight: selected
                                ? FontWeight.w700
                                : FontWeight.w500,
                            fontSize: 12,
                          ),
                        ),
                      ),
                    ),
                  );
                }).toList(),
              ),
            ),
            const SizedBox(height: 14),

            // Summary Info Banner
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: AppTheme.cardColor,
                borderRadius: BorderRadius.circular(18),
                border: Border.all(color: AppTheme.cardBorder),
              ),
              child: Row(
                children: [
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        expenseService.activeRangeLabel,
                        style: const TextStyle(
                          color: AppTheme.textMuted,
                          fontSize: 12,
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                      const SizedBox(height: 3),
                      Text(
                        '${transactions.length} Transaksi',
                        style: const TextStyle(
                          color: AppTheme.textPrimary,
                          fontWeight: FontWeight.bold,
                          fontSize: 15,
                        ),
                      ),
                    ],
                  ),
                  const Spacer(),
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.end,
                    children: [
                      if (currentTypeFilter == TransactionTypeFilter.all) ...[
                        Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Text(
                              '+${AppTheme.formatCurrency(incomeTotal)}',
                              style: const TextStyle(
                                color: AppTheme.emerald,
                                fontWeight: FontWeight.bold,
                                fontSize: 13,
                              ),
                            ),
                            const SizedBox(width: 8),
                            Text(
                              '-${AppTheme.formatCurrency(expenseTotal)}',
                              style: const TextStyle(
                                color: AppTheme.rose,
                                fontWeight: FontWeight.bold,
                                fontSize: 13,
                              ),
                            ),
                          ],
                        ),
                      ] else if (currentTypeFilter ==
                          TransactionTypeFilter.income) ...[
                        Text(
                          '+${AppTheme.formatCurrency(incomeTotal)}',
                          style: const TextStyle(
                            color: AppTheme.emerald,
                            fontWeight: FontWeight.bold,
                            fontSize: 16,
                          ),
                        ),
                      ] else ...[
                        Text(
                          '-${AppTheme.formatCurrency(expenseTotal)}',
                          style: const TextStyle(
                            color: AppTheme.rose,
                            fontWeight: FontWeight.bold,
                            fontSize: 16,
                          ),
                        ),
                      ],
                    ],
                  ),
                  if (filterType != ExpenseFilterType.thisMonth ||
                      currentTypeFilter != TransactionTypeFilter.all ||
                      expenseService.customRange != null) ...[
                    const SizedBox(width: 10),
                    IconButton(
                      tooltip: 'Reset Filter',
                      onPressed: expenseService.clearFilter,
                      icon: const Icon(
                        Icons.refresh_rounded,
                        color: AppTheme.textMuted,
                        size: 20,
                      ),
                    ),
                  ],
                ],
              ),
            ),
            const SizedBox(height: 16),

            // Transaction List
            if (transactions.isEmpty)
              Container(
                padding: const EdgeInsets.symmetric(
                  vertical: 40,
                  horizontal: 20,
                ),
                decoration: BoxDecoration(
                  color: AppTheme.cardColor,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: AppTheme.cardBorder),
                ),
                child: Center(
                  child: Column(
                    children: [
                      Container(
                        padding: const EdgeInsets.all(14),
                        decoration: BoxDecoration(
                          color: AppTheme.cardColorElevated,
                          shape: BoxShape.circle,
                        ),
                        child: const Icon(
                          Icons.search_off_rounded,
                          color: AppTheme.textMuted,
                          size: 30,
                        ),
                      ),
                      const SizedBox(height: 12),
                      Text(
                        _searchQuery.isNotEmpty
                            ? 'Tidak ada transaksi cocok dengan "$_searchQuery"'
                            : 'Belum ada transaksi pada periode ini',
                        textAlign: TextAlign.center,
                        style: const TextStyle(
                          color: AppTheme.textPrimary,
                          fontWeight: FontWeight.w600,
                          fontSize: 14,
                        ),
                      ),
                      const SizedBox(height: 4),
                      const Text(
                        'Coba sesuaikan filter atau kata kunci pencarian Anda.',
                        textAlign: TextAlign.center,
                        style: TextStyle(
                          color: AppTheme.textMuted,
                          fontSize: 12,
                        ),
                      ),
                    ],
                  ),
                ),
              )
            else
              ...transactions.map((expense) {
                final isIncome = expense.isIncome;
                final categoryColor = expense.categoryColor;
                final categoryIcon = expense.categoryIcon;
                final categoryLabel = expense.categoryLabel;

                return Dismissible(
                  key: ValueKey('expense_${expense.id}'),
                  direction: DismissDirection.endToStart,
                  confirmDismiss: (direction) async {
                    return await showDialog<bool>(
                      context: context,
                      builder: (dialogContext) {
                        return AlertDialog(
                          backgroundColor: AppTheme.cardColor,
                          title: const Text('Hapus transaksi?'),
                          content: Text(
                            'Anda yakin ingin menghapus "${expense.name}"?',
                          ),
                          actions: [
                            TextButton(
                              onPressed: () =>
                                  Navigator.pop(dialogContext, false),
                              child: const Text('Batal'),
                            ),
                            FilledButton(
                              onPressed: () =>
                                  Navigator.pop(dialogContext, true),
                              style: FilledButton.styleFrom(
                                backgroundColor: AppTheme.rose,
                              ),
                              child: const Text('Hapus'),
                            ),
                          ],
                        );
                      },
                    );
                  },
                  onDismissed: (_) async {
                    if (expense.id != null) {
                      await ExpenseService.instance.deleteExpense(expense.id!);
                      if (context.mounted) {
                        ScaffoldMessenger.of(context).showSnackBar(
                          SnackBar(
                            backgroundColor: AppTheme.cardColorElevated,
                            content: Text(
                              '"${expense.name}" berhasil dihapus.',
                            ),
                          ),
                        );
                      }
                    }
                  },
                  background: Container(
                    margin: const EdgeInsets.only(bottom: 10),
                    padding: const EdgeInsets.symmetric(horizontal: 20),
                    alignment: Alignment.centerRight,
                    decoration: BoxDecoration(
                      color: AppTheme.rose.withAlpha(40),
                      borderRadius: BorderRadius.circular(18),
                      border: Border.all(color: AppTheme.rose.withAlpha(90)),
                    ),
                    child: const Icon(
                      Icons.delete_outline_rounded,
                      color: AppTheme.rose,
                    ),
                  ),
                  child: Container(
                    margin: const EdgeInsets.only(bottom: 10),
                    child: Material(
                      color: AppTheme.cardColor,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(18),
                        side: const BorderSide(color: AppTheme.cardBorder),
                      ),
                      child: InkWell(
                        onTap: () => _showDetailBottomSheet(context, expense),
                        borderRadius: BorderRadius.circular(18),
                        child: Padding(
                          padding: const EdgeInsets.all(14),
                          child: Row(
                            children: [
                              Container(
                                width: 44,
                                height: 44,
                                decoration: BoxDecoration(
                                  color: categoryColor.withAlpha(35),
                                  borderRadius: BorderRadius.circular(14),
                                ),
                                child: Icon(
                                  categoryIcon,
                                  color: categoryColor,
                                  size: 20,
                                ),
                              ),
                              const SizedBox(width: 14),
                              Expanded(
                                child: Column(
                                  crossAxisAlignment:
                                      CrossAxisAlignment.start,
                                  children: [
                                    Text(
                                      expense.name,
                                      style: const TextStyle(
                                        color: AppTheme.textPrimary,
                                        fontWeight: FontWeight.w600,
                                        fontSize: 14,
                                      ),
                                    ),
                                    const SizedBox(height: 3),
                                    Row(
                                      children: [
                                        Container(
                                          padding: const EdgeInsets.symmetric(
                                            horizontal: 6,
                                            vertical: 2,
                                          ),
                                          decoration: BoxDecoration(
                                            color: categoryColor.withAlpha(25),
                                            borderRadius:
                                                BorderRadius.circular(6),
                                          ),
                                          child: Text(
                                            categoryLabel,
                                            style: TextStyle(
                                              color: categoryColor,
                                              fontSize: 10,
                                              fontWeight: FontWeight.w600,
                                            ),
                                          ),
                                        ),
                                        const SizedBox(width: 6),
                                        Text(
                                          AppTheme.formatDate(
                                            expense.date,
                                            'dd MMM yyyy',
                                          ),
                                          style: const TextStyle(
                                            color: AppTheme.textMuted,
                                            fontSize: 11,
                                          ),
                                        ),
                                      ],
                                    ),
                                    if (expense.notes != null &&
                                        expense.notes!.isNotEmpty) ...[
                                      const SizedBox(height: 4),
                                      Text(
                                        expense.notes!,
                                        maxLines: 1,
                                        overflow: TextOverflow.ellipsis,
                                        style: const TextStyle(
                                          color: AppTheme.textMuted,
                                          fontSize: 11,
                                          fontStyle: FontStyle.italic,
                                        ),
                                      ),
                                    ],
                                  ],
                                ),
                              ),
                              const SizedBox(width: 8),
                              Column(
                                crossAxisAlignment: CrossAxisAlignment.end,
                                children: [
                                  Text(
                                    isIncome
                                        ? '+${AppTheme.formatCurrency(expense.amount)}'
                                        : '-${AppTheme.formatCurrency(expense.amount)}',
                                    style: TextStyle(
                                      color: isIncome
                                          ? AppTheme.emerald
                                          : AppTheme.rose,
                                      fontWeight: FontWeight.bold,
                                      fontSize: 14,
                                    ),
                                  ),
                                  const SizedBox(height: 4),
                                  const Icon(
                                    Icons.chevron_right_rounded,
                                    size: 16,
                                    color: AppTheme.textMuted,
                                  ),
                                ],
                              ),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ),
                );
              }),
          ],
        ),
      ),
    );
  }

  Widget _buildTypeFilterChip({
    required String label,
    required bool selected,
    required VoidCallback onTap,
    IconData? icon,
    Color activeColor = AppTheme.primary,
  }) {
    return Expanded(
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: AnimatedContainer(
          duration: const Duration(milliseconds: 180),
          padding: const EdgeInsets.symmetric(vertical: 8),
          decoration: BoxDecoration(
            color: selected ? activeColor.withAlpha(45) : AppTheme.cardColor,
            borderRadius: BorderRadius.circular(12),
            border: Border.all(
              color: selected ? activeColor : AppTheme.cardBorder,
              width: selected ? 1.5 : 1,
            ),
          ),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              if (icon != null) ...[
                Icon(
                  icon,
                  size: 14,
                  color: selected ? Colors.white : AppTheme.textMuted,
                ),
                const SizedBox(width: 4),
              ],
              Text(
                label,
                style: TextStyle(
                  color: selected ? Colors.white : AppTheme.textSecondary,
                  fontWeight: selected ? FontWeight.bold : FontWeight.normal,
                  fontSize: 12,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
