import 'package:flutter/material.dart';

enum TransactionType { expense, income }

enum ExpenseCategory {
  makanan,
  transportasi,
  belanja,
  tagihan,
  hiburan,
  kesehatan,
  pendidikan,
  lainnya,
}

enum IncomeCategory {
  gaji,
  freelance,
  bisnis,
  investasi,
  hadiah,
  lainnya,
}

extension ExpenseCategoryExtension on ExpenseCategory {
  String get label {
    switch (this) {
      case ExpenseCategory.makanan:
        return 'Makanan';
      case ExpenseCategory.transportasi:
        return 'Transportasi';
      case ExpenseCategory.belanja:
        return 'Belanja';
      case ExpenseCategory.tagihan:
        return 'Tagihan';
      case ExpenseCategory.hiburan:
        return 'Hiburan';
      case ExpenseCategory.kesehatan:
        return 'Kesehatan';
      case ExpenseCategory.pendidikan:
        return 'Pendidikan';
      case ExpenseCategory.lainnya:
        return 'Lainnya';
    }
  }

  IconData get icon {
    switch (this) {
      case ExpenseCategory.makanan:
        return Icons.restaurant_rounded;
      case ExpenseCategory.transportasi:
        return Icons.directions_car_rounded;
      case ExpenseCategory.belanja:
        return Icons.shopping_bag_rounded;
      case ExpenseCategory.tagihan:
        return Icons.receipt_long_rounded;
      case ExpenseCategory.hiburan:
        return Icons.sports_esports_rounded;
      case ExpenseCategory.kesehatan:
        return Icons.favorite_rounded;
      case ExpenseCategory.pendidikan:
        return Icons.school_rounded;
      case ExpenseCategory.lainnya:
        return Icons.category_rounded;
    }
  }

  Color get color {
    switch (this) {
      case ExpenseCategory.makanan:
        return const Color(0xFFF97316); // Vibrant Orange
      case ExpenseCategory.transportasi:
        return const Color(0xFF38BDF8); // Sky Blue
      case ExpenseCategory.belanja:
        return const Color(0xFFA855F7); // Purple
      case ExpenseCategory.tagihan:
        return const Color(0xFFEC4899); // Pink
      case ExpenseCategory.hiburan:
        return const Color(0xFFF43F5E); // Rose
      case ExpenseCategory.kesehatan:
        return const Color(0xFF10B981); // Emerald Green
      case ExpenseCategory.pendidikan:
        return const Color(0xFFFBBF24); // Warm Amber
      case ExpenseCategory.lainnya:
        return const Color(0xFF94A3B8); // Slate
    }
  }

  static ExpenseCategory fromName(String value) {
    final normalized = value.trim().toLowerCase();
    return ExpenseCategory.values.firstWhere(
      (category) => category.name == normalized,
      orElse: () => ExpenseCategory.lainnya,
    );
  }
}

extension IncomeCategoryExtension on IncomeCategory {
  String get label {
    switch (this) {
      case IncomeCategory.gaji:
        return 'Gaji';
      case IncomeCategory.freelance:
        return 'Freelance';
      case IncomeCategory.bisnis:
        return 'Bisnis / Usaha';
      case IncomeCategory.investasi:
        return 'Investasi';
      case IncomeCategory.hadiah:
        return 'Hadiah / Bonus';
      case IncomeCategory.lainnya:
        return 'Lainnya';
    }
  }

  IconData get icon {
    switch (this) {
      case IncomeCategory.gaji:
        return Icons.payments_rounded;
      case IncomeCategory.freelance:
        return Icons.laptop_mac_rounded;
      case IncomeCategory.bisnis:
        return Icons.storefront_rounded;
      case IncomeCategory.investasi:
        return Icons.trending_up_rounded;
      case IncomeCategory.hadiah:
        return Icons.card_giftcard_rounded;
      case IncomeCategory.lainnya:
        return Icons.savings_rounded;
    }
  }

  Color get color {
    switch (this) {
      case IncomeCategory.gaji:
        return const Color(0xFF10B981); // Emerald Green
      case IncomeCategory.freelance:
        return const Color(0xFF06B6D4); // Cyan
      case IncomeCategory.bisnis:
        return const Color(0xFF8B5CF6); // Violet
      case IncomeCategory.investasi:
        return const Color(0xFF3B82F6); // Blue
      case IncomeCategory.hadiah:
        return const Color(0xFFF59E0B); // Amber
      case IncomeCategory.lainnya:
        return const Color(0xFF14B8A6); // Teal
    }
  }

  static IncomeCategory fromName(String value) {
    final normalized = value.trim().toLowerCase();
    return IncomeCategory.values.firstWhere(
      (category) => category.name == normalized,
      orElse: () => IncomeCategory.lainnya,
    );
  }
}

enum ExpenseFilterType { today, last7Days, thisMonth, custom }
enum TransactionTypeFilter { all, expense, income }

class Expense {
  final int? id;
  final String name;
  final double amount;
  final ExpenseCategory category;
  final IncomeCategory? incomeCategory;
  final DateTime date;
  final String? notes;
  final TransactionType type;

  Expense({
    this.id,
    required this.name,
    required this.amount,
    required this.category,
    this.incomeCategory,
    required this.date,
    this.notes,
    this.type = TransactionType.expense,
  });

  bool get isIncome => type == TransactionType.income;
  bool get isExpense => type == TransactionType.expense;

  String get categoryLabel => isIncome
      ? (incomeCategory?.label ?? 'Pemasukan')
      : category.label;

  IconData get categoryIcon => isIncome
      ? (incomeCategory?.icon ?? Icons.payments_rounded)
      : category.icon;

  Color get categoryColor => isIncome
      ? (incomeCategory?.color ?? const Color(0xFF10B981))
      : category.color;

  Expense copyWith({
    int? id,
    String? name,
    double? amount,
    ExpenseCategory? category,
    IncomeCategory? incomeCategory,
    DateTime? date,
    String? notes,
    TransactionType? type,
  }) {
    return Expense(
      id: id ?? this.id,
      name: name ?? this.name,
      amount: amount ?? this.amount,
      category: category ?? this.category,
      incomeCategory: incomeCategory ?? this.incomeCategory,
      date: date ?? this.date,
      notes: notes ?? this.notes,
      type: type ?? this.type,
    );
  }

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'name': name,
      'amount': amount,
      'category': isIncome
          ? (incomeCategory?.name ?? 'lainnya')
          : category.name,
      'date': date.millisecondsSinceEpoch,
      'notes': notes ?? '',
      'type': type.name,
    };
  }

  factory Expense.fromMap(Map<String, dynamic> map) {
    final typeStr = map['type'] as String? ?? 'expense';
    final type =
        typeStr == 'income' ? TransactionType.income : TransactionType.expense;
    final catStr = map['category'] as String? ?? 'lainnya';

    return Expense(
      id: map['id'] as int?,
      name: map['name'] as String? ??
          (type == TransactionType.income ? 'Pemasukan' : 'Pengeluaran'),
      amount: (map['amount'] as num?)?.toDouble() ?? 0,
      category: ExpenseCategoryExtension.fromName(catStr),
      incomeCategory:
          type == TransactionType.income ? IncomeCategoryExtension.fromName(catStr) : null,
      date: DateTime.fromMillisecondsSinceEpoch(
        (map['date'] as num?)?.toInt() ?? DateTime.now().millisecondsSinceEpoch,
      ),
      notes: map['notes'] as String?,
      type: type,
    );
  }
}
