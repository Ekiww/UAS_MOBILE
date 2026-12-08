import 'package:flutter/material.dart';
import 'package:intl/intl.dart';

import '../database/database_helper.dart';
import '../models/expense.dart';

class ExpenseService extends ChangeNotifier {
  ExpenseService._();

  static final ExpenseService instance = ExpenseService._();

  final List<Expense> _transactions = [];
  bool _isInitialized = false;
  ExpenseFilterType filterType = ExpenseFilterType.thisMonth;
  TransactionTypeFilter typeFilter = TransactionTypeFilter.all;
  DateTimeRange? customRange;
  DateTime? lastUpdatedAt;
  double _monthlySpendingLimit = 2500000;

  List<Expense> get allTransactions => [..._transactions];
  double get monthlySpendingLimit => _monthlySpendingLimit;

  Future<void> initialize() async {
    if (_isInitialized) {
      return;
    }

    _transactions.clear();
    final data = await DatabaseHelper.instance.fetchExpenses();
    _transactions.addAll(data);

    final savedLimit =
        await DatabaseHelper.instance.getSetting('monthly_limit');
    if (savedLimit != null) {
      _monthlySpendingLimit =
          double.tryParse(savedLimit) ?? _monthlySpendingLimit;
    }

    lastUpdatedAt = DateTime.now();
    _isInitialized = true;
    notifyListeners();
  }

  Future<void> refreshTransactions() async {
    _transactions.clear();
    final data = await DatabaseHelper.instance.fetchExpenses();
    _transactions.addAll(data);

    final savedLimit =
        await DatabaseHelper.instance.getSetting('monthly_limit');
    if (savedLimit != null) {
      _monthlySpendingLimit =
          double.tryParse(savedLimit) ?? _monthlySpendingLimit;
    }

    lastUpdatedAt = DateTime.now();
    notifyListeners();
  }

  Future<void> updateSpendingLimit(double newLimit) async {
    _monthlySpendingLimit = newLimit;
    await DatabaseHelper.instance.setSetting(
      'monthly_limit',
      newLimit.toString(),
    );
    notifyListeners();
  }

  List<Expense> get filteredTransactions {
    final range = activeRange;
    final filtered = _transactions.where((expense) {
      final inRange = !expense.date.isBefore(range.start) &&
          !expense.date.isAfter(range.end);
      if (!inRange) return false;

      switch (typeFilter) {
        case TransactionTypeFilter.all:
          return true;
        case TransactionTypeFilter.expense:
          return expense.isExpense;
        case TransactionTypeFilter.income:
          return expense.isIncome;
      }
    }).toList();

    filtered.sort((a, b) {
      final dateComparison = b.date.compareTo(a.date);
      if (dateComparison != 0) {
        return dateComparison;
      }
      return (b.id ?? 0).compareTo(a.id ?? 0);
    });
    return filtered;
  }

  List<Expense> get recentTransactions => filteredTransactions.take(5).toList();

  double get totalExpenseForActiveRange => filteredTransactions
      .where((e) => e.isExpense)
      .fold<double>(0, (sum, item) => sum + item.amount);

  double get totalIncomeForActiveRange => filteredTransactions
      .where((e) => e.isIncome)
      .fold<double>(0, (sum, item) => sum + item.amount);

  double get netBalanceForActiveRange =>
      totalIncomeForActiveRange - totalExpenseForActiveRange;

  // Kept for backward compatibility
  double get totalForActiveRange => totalExpenseForActiveRange;

  double get totalThisMonthExpense {
    final currentMonth = _rangeForType(ExpenseFilterType.thisMonth);
    return _transactions
        .where(
          (expense) =>
              expense.isExpense &&
              !expense.date.isBefore(currentMonth.start) &&
              !expense.date.isAfter(currentMonth.end),
        )
        .fold<double>(0, (sum, item) => sum + item.amount);
  }

  double get totalThisMonthIncome {
    final currentMonth = _rangeForType(ExpenseFilterType.thisMonth);
    return _transactions
        .where(
          (expense) =>
              expense.isIncome &&
              !expense.date.isBefore(currentMonth.start) &&
              !expense.date.isAfter(currentMonth.end),
        )
        .fold<double>(0, (sum, item) => sum + item.amount);
  }

  // Backward compatibility
  double get totalThisMonth => totalThisMonthExpense;

  double get netBalanceThisMonth =>
      totalThisMonthIncome - totalThisMonthExpense;

  double get spendingLimitPercentage => _monthlySpendingLimit > 0
      ? (totalThisMonthExpense / _monthlySpendingLimit) * 100
      : 0;

  double get spendingLimitRatio => _monthlySpendingLimit > 0
      ? (totalThisMonthExpense / _monthlySpendingLimit).clamp(0.0, 1.0)
      : 0.0;

  double get remainingBudget => _monthlySpendingLimit - totalThisMonthExpense;

  bool get isNearSpendingLimit =>
      spendingLimitPercentage >= 70 && spendingLimitPercentage < 100;

  bool get isExceedingSpendingLimit =>
      _monthlySpendingLimit > 0 &&
      totalThisMonthExpense >= _monthlySpendingLimit;

  Map<ExpenseCategory, double> get categoryTotals {
    final totals = <ExpenseCategory, double>{};
    for (final category in ExpenseCategory.values) {
      totals[category] = 0;
    }

    for (final expense in filteredTransactions) {
      if (expense.isExpense) {
        totals[expense.category] =
            (totals[expense.category] ?? 0) + expense.amount;
      }
    }

    totals.removeWhere((_, value) => value <= 0);
    return totals;
  }

  Map<IncomeCategory, double> get incomeCategoryTotals {
    final totals = <IncomeCategory, double>{};
    for (final category in IncomeCategory.values) {
      totals[category] = 0;
    }

    for (final expense in filteredTransactions) {
      if (expense.isIncome && expense.incomeCategory != null) {
        totals[expense.incomeCategory!] =
            (totals[expense.incomeCategory!] ?? 0) + expense.amount;
      }
    }

    totals.removeWhere((_, value) => value <= 0);
    return totals;
  }

  DateTimeRange get activeRange {
    return _rangeForType(filterType);
  }

  String get activeRangeLabel {
    switch (filterType) {
      case ExpenseFilterType.today:
        return 'Hari ini';
      case ExpenseFilterType.last7Days:
        return '7 hari terakhir';
      case ExpenseFilterType.thisMonth:
        return 'Bulan ini';
      case ExpenseFilterType.custom:
        return _customRangeLabel();
    }
  }

  String _customRangeLabel() {
    final range = customRange;
    if (range == null) {
      return DateFormat('MMMM yyyy', 'id_ID').format(DateTime.now());
    }

    if (range.start.year == range.end.year &&
        range.start.month == range.end.month) {
      return DateFormat('MMMM yyyy', 'id_ID').format(range.start);
    }

    final startLabel = DateFormat('dd MMM yyyy', 'id_ID').format(range.start);
    final endLabel = DateFormat('dd MMM yyyy', 'id_ID').format(range.end);
    return '$startLabel - $endLabel';
  }

  DateTimeRange _rangeForType(ExpenseFilterType type) {
    final now = DateTime.now();

    switch (type) {
      case ExpenseFilterType.today:
        final start = DateTime(now.year, now.month, now.day);
        final end = DateTime(now.year, now.month, now.day, 23, 59, 59, 999);
        return DateTimeRange(start: start, end: end);
      case ExpenseFilterType.last7Days:
        final start = DateTime(now.year, now.month, now.day - 6);
        final end = DateTime(now.year, now.month, now.day, 23, 59, 59, 999);
        return DateTimeRange(start: start, end: end);
      case ExpenseFilterType.thisMonth:
        final start = DateTime(now.year, now.month, 1);
        final end = DateTime(now.year, now.month + 1, 0, 23, 59, 59, 999);
        return DateTimeRange(start: start, end: end);
      case ExpenseFilterType.custom:
        if (customRange != null) {
          return DateTimeRange(
            start: DateTime(
              customRange!.start.year,
              customRange!.start.month,
              customRange!.start.day,
            ),
            end: DateTime(
              customRange!.end.year,
              customRange!.end.month,
              customRange!.end.day,
              23,
              59,
              59,
              999,
            ),
          );
        }
        final monthStart = DateTime(now.year, now.month, 1);
        final monthEnd = DateTime(now.year, now.month + 1, 0, 23, 59, 59, 999);
        return DateTimeRange(start: monthStart, end: monthEnd);
    }
  }

  Future<void> addExpense(Expense expense) async {
    await DatabaseHelper.instance.insertExpense(expense);
    await refreshTransactions();
  }

  Future<void> updateExpense(Expense expense) async {
    if (expense.id == null) return;
    await DatabaseHelper.instance.updateExpense(expense);
    await refreshTransactions();
  }

  Future<void> deleteExpense(int id) async {
    await DatabaseHelper.instance.deleteExpense(id);
    await refreshTransactions();
  }

  void setFilter(ExpenseFilterType type, {DateTimeRange? range}) {
    filterType = type;
    customRange = type == ExpenseFilterType.custom ? range : null;
    notifyListeners();
  }

  void setTypeFilter(TransactionTypeFilter type) {
    typeFilter = type;
    notifyListeners();
  }

  void clearFilter() {
    filterType = ExpenseFilterType.thisMonth;
    typeFilter = TransactionTypeFilter.all;
    customRange = null;
    notifyListeners();
  }
}
