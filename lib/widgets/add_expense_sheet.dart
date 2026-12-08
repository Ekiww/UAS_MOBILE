import 'package:flutter/material.dart';
import 'package:intl/intl.dart';

import '../models/expense.dart';
import '../services/expense_service.dart';
import '../theme/app_theme.dart';

class AddExpenseSheet extends StatefulWidget {
  const AddExpenseSheet({
    super.key,
    this.initialType = TransactionType.expense,
    this.transaction,
  });

  final TransactionType initialType;
  final Expense? transaction;

  @override
  State<AddExpenseSheet> createState() => _AddExpenseSheetState();
}

class _AddExpenseSheetState extends State<AddExpenseSheet> {
  final _formKey = GlobalKey<FormState>();
  final _nameController = TextEditingController();
  final _amountController = TextEditingController();
  final _notesController = TextEditingController();

  late TransactionType _type;
  ExpenseCategory _selectedExpenseCategory = ExpenseCategory.makanan;
  IncomeCategory _selectedIncomeCategory = IncomeCategory.gaji;
  DateTime _selectedDate = DateTime.now();

  final List<int> _expenseQuickAmounts = [
    10000,
    20000,
    50000,
    100000,
    250000,
    500000,
  ];

  final List<int> _incomeQuickAmounts = [
    50000,
    100000,
    500000,
    1000000,
    2500000,
    5000000,
  ];

  @override
  void initState() {
    super.initState();
    final transaction = widget.transaction;
    _type = transaction?.type ?? widget.initialType;
    if (transaction != null) {
      _nameController.text = transaction.name;
      _amountController.text =
          NumberFormat.decimalPattern('id_ID').format(transaction.amount);
      _notesController.text = transaction.notes ?? '';
      _selectedDate = transaction.date;
      _selectedExpenseCategory = transaction.category;
      _selectedIncomeCategory =
          transaction.incomeCategory ?? IncomeCategory.gaji;
    }
  }

  @override
  void dispose() {
    _nameController.dispose();
    _amountController.dispose();
    _notesController.dispose();
    super.dispose();
  }

  List<int> get _currentQuickAmounts =>
      _type == TransactionType.expense ? _expenseQuickAmounts : _incomeQuickAmounts;

  void _addQuickAmount(int value) {
    final currentText = _amountController.text
        .replaceAll('.', '')
        .replaceAll(',', '');
    final currentVal = int.tryParse(currentText) ?? 0;
    final newVal = currentVal + value;
    final formatted = NumberFormat.decimalPattern('id_ID').format(newVal);
    _amountController.text = formatted;
    _amountController.selection = TextSelection.fromPosition(
      TextPosition(offset: _amountController.text.length),
    );
    setState(() {});
  }

  void _onAmountChanged(String val) {
    final clean = val.replaceAll('.', '').replaceAll(',', '');
    if (clean.isEmpty) return;
    final number = int.tryParse(clean);
    if (number != null) {
      final formatted = NumberFormat.decimalPattern('id_ID').format(number);
      if (formatted != val) {
        _amountController.value = TextEditingValue(
          text: formatted,
          selection: TextSelection.collapsed(offset: formatted.length),
        );
      }
    }
  }

  Future<void> _pickDate() async {
    final pickedDate = await showDatePicker(
      context: context,
      initialDate: _selectedDate,
      firstDate: DateTime(2020),
      lastDate: DateTime(2100),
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

    if (pickedDate != null) {
      setState(() {
        _selectedDate = pickedDate;
      });
    }
  }

  bool _isSameDay(DateTime a, DateTime b) {
    return a.year == b.year && a.month == b.month && a.day == b.day;
  }

  Future<void> _saveTransaction() async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    final name = _nameController.text.trim();
    final amount = double.tryParse(
          _amountController.text.replaceAll('.', '').replaceAll(',', '.'),
        ) ??
        0;
    final notes = _notesController.text.trim();

    if (name.isEmpty || amount <= 0) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          backgroundColor: AppTheme.rose,
          behavior: SnackBarBehavior.floating,
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
          content: const Text(
            'Nominal dan keterangan harus diisi dengan benar.',
            style: TextStyle(color: Colors.white),
          ),
        ),
      );
      return;
    }

    final newTransaction = Expense(
      id: widget.transaction?.id,
      name: name,
      amount: amount,
      category: _type == TransactionType.expense
          ? _selectedExpenseCategory
          : ExpenseCategory.lainnya,
      incomeCategory:
          _type == TransactionType.income ? _selectedIncomeCategory : null,
      type: _type,
      date: _selectedDate,
      notes: notes.isEmpty ? null : notes,
    );

    if (widget.transaction == null) {
      await ExpenseService.instance.addExpense(newTransaction);
    } else {
      await ExpenseService.instance.updateExpense(newTransaction);
    }

    if (!mounted) {
      return;
    }

    Navigator.pop(context);
    final isIncome = _type == TransactionType.income;
    final actionLabel = widget.transaction == null
        ? (isIncome ? 'Pemasukan berhasil ditambahkan.' : 'Pengeluaran berhasil ditambahkan.')
        : 'Perubahan transaksi berhasil disimpan.';
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        backgroundColor: isIncome ? AppTheme.emerald : AppTheme.primary,
        behavior: SnackBarBehavior.floating,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        content: Row(
          children: [
            const Icon(Icons.check_circle_rounded, color: Colors.white, size: 20),
            const SizedBox(width: 8),
            Text(
              actionLabel,
              style: const TextStyle(
                color: Colors.white,
                fontWeight: FontWeight.w600,
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildTypeToggle() {
    return Container(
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
                  _type = TransactionType.expense;
                });
              },
              borderRadius: BorderRadius.circular(12),
              child: AnimatedContainer(
                duration: const Duration(milliseconds: 200),
                padding: const EdgeInsets.symmetric(vertical: 10),
                decoration: BoxDecoration(
                  color: _type == TransactionType.expense
                      ? AppTheme.rose.withAlpha(45)
                      : Colors.transparent,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(
                    color: _type == TransactionType.expense
                        ? AppTheme.rose
                        : Colors.transparent,
                  ),
                ),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Icon(
                      Icons.arrow_outward_rounded,
                      size: 16,
                      color: _type == TransactionType.expense
                          ? Colors.white
                          : AppTheme.textMuted,
                    ),
                    const SizedBox(width: 6),
                    Text(
                      'Pengeluaran',
                      style: TextStyle(
                        color: _type == TransactionType.expense
                            ? Colors.white
                            : AppTheme.textSecondary,
                        fontWeight: _type == TransactionType.expense
                            ? FontWeight.bold
                            : FontWeight.normal,
                        fontSize: 13,
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
          const SizedBox(width: 6),
          Expanded(
            child: InkWell(
              onTap: () {
                setState(() {
                  _type = TransactionType.income;
                });
              },
              borderRadius: BorderRadius.circular(12),
              child: AnimatedContainer(
                duration: const Duration(milliseconds: 200),
                padding: const EdgeInsets.symmetric(vertical: 10),
                decoration: BoxDecoration(
                  color: _type == TransactionType.income
                      ? AppTheme.emerald.withAlpha(45)
                      : Colors.transparent,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(
                    color: _type == TransactionType.income
                        ? AppTheme.emerald
                        : Colors.transparent,
                  ),
                ),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Icon(
                      Icons.arrow_downward_rounded,
                      size: 16,
                      color: _type == TransactionType.income
                          ? Colors.white
                          : AppTheme.textMuted,
                    ),
                    const SizedBox(width: 6),
                    Text(
                      'Pemasukan',
                      style: TextStyle(
                        color: _type == TransactionType.income
                            ? Colors.white
                            : AppTheme.textSecondary,
                        fontWeight: _type == TransactionType.income
                            ? FontWeight.bold
                            : FontWeight.normal,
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
    );
  }

  @override
  Widget build(BuildContext context) {
    final now = DateTime.now();
    final isToday = _isSameDay(_selectedDate, now);
    final isYesterday = _isSameDay(
      _selectedDate,
      now.subtract(const Duration(days: 1)),
    );
    final isIncome = _type == TransactionType.income;
    final activeAccentColor = isIncome ? AppTheme.emerald : AppTheme.rose;

    return Container(
      padding: EdgeInsets.only(
        bottom: MediaQuery.of(context).viewInsets.bottom,
      ),
      decoration: const BoxDecoration(
        color: AppTheme.bgSurface,
        borderRadius: BorderRadius.vertical(top: Radius.circular(28)),
        border: Border(
          top: BorderSide(color: AppTheme.cardBorder, width: 1.5),
        ),
      ),
      child: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(20, 12, 20, 24),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Pull handle
                Center(
                  child: Container(
                    width: 44,
                    height: 4,
                    margin: const EdgeInsets.only(bottom: 16),
                    decoration: BoxDecoration(
                      color: Colors.white.withAlpha(40),
                      borderRadius: BorderRadius.circular(10),
                    ),
                  ),
                ),
                // Header
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          widget.transaction == null
                              ? (isIncome ? 'Catat Pemasukan' : 'Catat Pengeluaran')
                              : (isIncome ? 'Edit Pemasukan' : 'Edit Pengeluaran'),
                          style: const TextStyle(
                            fontSize: 20,
                            fontWeight: FontWeight.bold,
                            color: AppTheme.textPrimary,
                          ),
                        ),
                        const SizedBox(height: 2),
                        Text(
                          widget.transaction == null
                              ? (isIncome
                                  ? 'Tambah dana masuk ke dompet Anda'
                                  : 'Isi detail transaksi pengeluaran baru')
                              : 'Perbarui detail transaksi ini',
                          style: const TextStyle(
                            fontSize: 12,
                            color: AppTheme.textMuted,
                          ),
                        ),
                      ],
                    ),
                    IconButton(
                      onPressed: () => Navigator.pop(context),
                      style: IconButton.styleFrom(
                        backgroundColor: AppTheme.cardColorElevated,
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(12),
                          side: const BorderSide(color: AppTheme.cardBorder),
                        ),
                      ),
                      icon: const Icon(
                        Icons.close_rounded,
                        color: AppTheme.textSecondary,
                        size: 20,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),

                // Transaction Type Switch
                _buildTypeToggle(),
                const SizedBox(height: 18),

                // Hero Amount Display & Input
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 16),
                  decoration: BoxDecoration(
                    color: AppTheme.cardColorElevated,
                    borderRadius: BorderRadius.circular(20),
                    border: Border.all(
                      color: activeAccentColor.withAlpha(80),
                      width: 1.2,
                    ),
                  ),
                  child: Column(
                    children: [
                      Text(
                        isIncome ? 'NOMINAL PEMASUKAN' : 'NOMINAL PENGELUARAN',
                        style: const TextStyle(
                          color: AppTheme.textMuted,
                          fontSize: 11,
                          fontWeight: FontWeight.w700,
                          letterSpacing: 1.2,
                        ),
                      ),
                      const SizedBox(height: 8),
                      Row(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Text(
                            'Rp',
                            style: TextStyle(
                              fontSize: 24,
                              fontWeight: FontWeight.w700,
                              color: activeAccentColor,
                            ),
                          ),
                          const SizedBox(width: 8),
                          Flexible(
                            child: TextFormField(
                              controller: _amountController,
                              keyboardType: TextInputType.number,
                              textAlign: TextAlign.center,
                              onChanged: _onAmountChanged,
                              style: const TextStyle(
                                fontSize: 32,
                                fontWeight: FontWeight.bold,
                                color: Colors.white,
                                letterSpacing: 0.5,
                              ),
                              decoration: const InputDecoration(
                                hintText: '0',
                                hintStyle: TextStyle(
                                  color: AppTheme.textMuted,
                                  fontSize: 32,
                                  fontWeight: FontWeight.bold,
                                ),
                                filled: false,
                                border: InputBorder.none,
                                enabledBorder: InputBorder.none,
                                focusedBorder: InputBorder.none,
                                errorBorder: InputBorder.none,
                                contentPadding: EdgeInsets.zero,
                              ),
                              validator: (value) {
                                if (value == null || value.trim().isEmpty) {
                                  return 'Nominal wajib diisi.';
                                }
                                final parsed = double.tryParse(
                                  value.replaceAll('.', '').replaceAll(',', '.'),
                                );
                                if (parsed == null || parsed <= 0) {
                                  return 'Nominal harus lebih dari 0.';
                                }
                                return null;
                              },
                            ),
                          ),
                        ],
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 12),

                // Quick Amount Shortcuts
                SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: Row(
                    children: _currentQuickAmounts.map((val) {
                      final label = val >= 1000000
                          ? '+${val ~/ 1000000}jt'
                          : '+${val ~/ 1000}rb';
                      return Padding(
                        padding: const EdgeInsets.only(right: 8),
                        child: InkWell(
                          onTap: () => _addQuickAmount(val),
                          borderRadius: BorderRadius.circular(10),
                          child: Container(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 12,
                              vertical: 7,
                            ),
                            decoration: BoxDecoration(
                              color: AppTheme.cardColor,
                              borderRadius: BorderRadius.circular(10),
                              border: Border.all(color: AppTheme.cardBorder),
                            ),
                            child: Text(
                              label,
                              style: TextStyle(
                                color: activeAccentColor,
                                fontWeight: FontWeight.w600,
                                fontSize: 12,
                              ),
                            ),
                          ),
                        ),
                      );
                    }).toList(),
                  ),
                ),
                const SizedBox(height: 18),

                // Name / Description Field
                TextFormField(
                  controller: _nameController,
                  style: const TextStyle(color: Colors.white),
                  decoration: InputDecoration(
                    labelText: isIncome ? 'Nama sumber pemasukan' : 'Nama pengeluaran',
                    hintText: isIncome
                        ? 'Contoh: Gaji bulanan, Freelance desain'
                        : 'Contoh: Kopi, Bensin, Belanja mingguan',
                    prefixIcon: const Icon(
                      Icons.edit_note_rounded,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) {
                      return 'Nama transaksi wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 16),

                // Category Selector
                const Text(
                  'Kategori',
                  style: TextStyle(
                    color: AppTheme.textSecondary,
                    fontSize: 13,
                    fontWeight: FontWeight.w600,
                  ),
                ),
                const SizedBox(height: 8),
                SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: Row(
                    children: isIncome
                        ? IncomeCategory.values.map((cat) {
                            final isSelected = _selectedIncomeCategory == cat;
                            return Padding(
                              padding: const EdgeInsets.only(right: 8),
                              child: InkWell(
                                onTap: () {
                                  setState(() {
                                    _selectedIncomeCategory = cat;
                                  });
                                },
                                borderRadius: BorderRadius.circular(14),
                                child: AnimatedContainer(
                                  duration: const Duration(milliseconds: 200),
                                  padding: const EdgeInsets.symmetric(
                                    horizontal: 12,
                                    vertical: 9,
                                  ),
                                  decoration: BoxDecoration(
                                    color: isSelected
                                        ? cat.color.withAlpha(45)
                                        : AppTheme.cardColorElevated,
                                    borderRadius: BorderRadius.circular(14),
                                    border: Border.all(
                                      color: isSelected
                                          ? cat.color
                                          : AppTheme.cardBorder,
                                      width: isSelected ? 1.5 : 1,
                                    ),
                                  ),
                                  child: Row(
                                    mainAxisSize: MainAxisSize.min,
                                    children: [
                                      Icon(
                                        cat.icon,
                                        color: isSelected
                                            ? cat.color
                                            : AppTheme.textMuted,
                                        size: 18,
                                      ),
                                      const SizedBox(width: 8),
                                      Text(
                                        cat.label,
                                        style: TextStyle(
                                          color: isSelected
                                              ? Colors.white
                                              : AppTheme.textSecondary,
                                          fontWeight: isSelected
                                              ? FontWeight.w700
                                              : FontWeight.normal,
                                          fontSize: 12,
                                        ),
                                      ),
                                    ],
                                  ),
                                ),
                              ),
                            );
                          }).toList()
                        : ExpenseCategory.values.map((category) {
                            final isSelected =
                                _selectedExpenseCategory == category;
                            return Padding(
                              padding: const EdgeInsets.only(right: 8),
                              child: InkWell(
                                onTap: () {
                                  setState(() {
                                    _selectedExpenseCategory = category;
                                  });
                                },
                                borderRadius: BorderRadius.circular(14),
                                child: AnimatedContainer(
                                  duration: const Duration(milliseconds: 200),
                                  padding: const EdgeInsets.symmetric(
                                    horizontal: 12,
                                    vertical: 9,
                                  ),
                                  decoration: BoxDecoration(
                                    color: isSelected
                                        ? category.color.withAlpha(45)
                                        : AppTheme.cardColorElevated,
                                    borderRadius: BorderRadius.circular(14),
                                    border: Border.all(
                                      color: isSelected
                                          ? category.color
                                          : AppTheme.cardBorder,
                                      width: isSelected ? 1.5 : 1,
                                    ),
                                  ),
                                  child: Row(
                                    mainAxisSize: MainAxisSize.min,
                                    children: [
                                      Icon(
                                        category.icon,
                                        color: isSelected
                                            ? category.color
                                            : AppTheme.textMuted,
                                        size: 18,
                                      ),
                                      const SizedBox(width: 8),
                                      Text(
                                        category.label,
                                        style: TextStyle(
                                          color: isSelected
                                              ? Colors.white
                                              : AppTheme.textSecondary,
                                          fontWeight: isSelected
                                              ? FontWeight.w700
                                              : FontWeight.normal,
                                          fontSize: 12,
                                        ),
                                      ),
                                    ],
                                  ),
                                ),
                              ),
                            );
                          }).toList(),
                  ),
                ),
                const SizedBox(height: 16),

                // Date Selection with Shortcuts
                const Text(
                  'Tanggal Transaksi',
                  style: TextStyle(
                    color: AppTheme.textSecondary,
                    fontSize: 13,
                    fontWeight: FontWeight.w600,
                  ),
                ),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Expanded(
                      child: InkWell(
                        onTap: () {
                          setState(() {
                            _selectedDate = now;
                          });
                        },
                        borderRadius: BorderRadius.circular(12),
                        child: Container(
                          padding: const EdgeInsets.symmetric(vertical: 11),
                          decoration: BoxDecoration(
                            color: isToday
                                ? AppTheme.primary.withAlpha(40)
                                : AppTheme.cardColorElevated,
                            borderRadius: BorderRadius.circular(12),
                            border: Border.all(
                              color: isToday
                                  ? AppTheme.primary
                                  : AppTheme.cardBorder,
                            ),
                          ),
                          alignment: Alignment.center,
                          child: Text(
                            'Hari ini',
                            style: TextStyle(
                              color: isToday ? Colors.white : AppTheme.textSecondary,
                              fontWeight:
                                  isToday ? FontWeight.w700 : FontWeight.normal,
                              fontSize: 13,
                            ),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: InkWell(
                        onTap: () {
                          setState(() {
                            _selectedDate = now.subtract(const Duration(days: 1));
                          });
                        },
                        borderRadius: BorderRadius.circular(12),
                        child: Container(
                          padding: const EdgeInsets.symmetric(vertical: 11),
                          decoration: BoxDecoration(
                            color: isYesterday
                                ? AppTheme.primary.withAlpha(40)
                                : AppTheme.cardColorElevated,
                            borderRadius: BorderRadius.circular(12),
                            border: Border.all(
                              color: isYesterday
                                  ? AppTheme.primary
                                  : AppTheme.cardBorder,
                            ),
                          ),
                          alignment: Alignment.center,
                          child: Text(
                            'Kemarin',
                            style: TextStyle(
                              color: isYesterday
                                  ? Colors.white
                                  : AppTheme.textSecondary,
                              fontWeight: isYesterday
                                  ? FontWeight.w700
                                  : FontWeight.normal,
                              fontSize: 13,
                            ),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      flex: 2,
                      child: InkWell(
                        onTap: _pickDate,
                        borderRadius: BorderRadius.circular(12),
                        child: Container(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 10,
                            vertical: 11,
                          ),
                          decoration: BoxDecoration(
                            color: (!isToday && !isYesterday)
                                ? AppTheme.primary.withAlpha(40)
                                : AppTheme.cardColorElevated,
                            borderRadius: BorderRadius.circular(12),
                            border: Border.all(
                              color: (!isToday && !isYesterday)
                                  ? AppTheme.primary
                                  : AppTheme.cardBorder,
                            ),
                          ),
                          child: Row(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              const Icon(
                                Icons.calendar_today_rounded,
                                size: 15,
                                color: AppTheme.primaryLight,
                              ),
                              const SizedBox(width: 6),
                              Text(
                                AppTheme.formatDate(_selectedDate, 'dd MMM yyyy'),
                                style: TextStyle(
                                  color: (!isToday && !isYesterday)
                                      ? Colors.white
                                      : AppTheme.textSecondary,
                                  fontWeight: (!isToday && !isYesterday)
                                      ? FontWeight.w700
                                      : FontWeight.normal,
                                  fontSize: 12,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),

                // Notes Field
                TextFormField(
                  controller: _notesController,
                  maxLines: 2,
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(
                    labelText: 'Catatan (opsional)',
                    hintText: 'Tambahkan catatan jika diperlukan...',
                    prefixIcon: Icon(
                      Icons.notes_rounded,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                ),
                const SizedBox(height: 24),

                // Submit Button
                InkWell(
                  onTap: _saveTransaction,
                  borderRadius: BorderRadius.circular(16),
                  child: Container(
                    width: double.infinity,
                    padding: const EdgeInsets.symmetric(vertical: 16),
                    decoration: BoxDecoration(
                      gradient: isIncome
                          ? const LinearGradient(
                              colors: [Color(0xFF059669), Color(0xFF10B981)],
                              begin: Alignment.topLeft,
                              end: Alignment.bottomRight,
                            )
                          : AppTheme.primaryGradient,
                      borderRadius: BorderRadius.circular(16),
                      boxShadow: [
                        BoxShadow(
                          color: (isIncome ? AppTheme.emerald : AppTheme.primary)
                              .withAlpha(80),
                          blurRadius: 18,
                          offset: const Offset(0, 6),
                        ),
                      ],
                    ),
                    alignment: Alignment.center,
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        const Icon(
                          Icons.check_circle_rounded,
                          color: Colors.white,
                          size: 20,
                        ),
                        const SizedBox(width: 10),
                        Text(
                          widget.transaction == null
                              ? (isIncome ? 'Simpan Pemasukan' : 'Simpan Pengeluaran')
                              : 'Simpan Perubahan',
                          style: const TextStyle(
                            color: Colors.white,
                            fontWeight: FontWeight.bold,
                            fontSize: 15,
                            letterSpacing: 0.3,
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
