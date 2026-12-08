import 'package:path/path.dart';
import 'package:sqflite/sqflite.dart';

import '../models/expense.dart';

class DatabaseHelper {
  DatabaseHelper._privateConstructor();

  static final DatabaseHelper instance = DatabaseHelper._privateConstructor();

  static Database? _database;

  Future<Database> get database async {
    if (_database != null) {
      return _database!;
    }

    _database = await _initDatabase();
    return _database!;
  }

  Future<Database> _initDatabase() async {
    final dbPath = await getDatabasesPath();
    final path = join(dbPath, 'expense_tracker.db');

    return openDatabase(
      path,
      version: 2,
      onCreate: _createDb,
      onUpgrade: _onUpgrade,
    );
  }

  Future<void> _createDb(Database db, int version) async {
    await db.execute('''
      CREATE TABLE expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        date INTEGER NOT NULL,
        notes TEXT,
        type TEXT NOT NULL DEFAULT 'expense'
      )
    ''');

    await db.execute('''
      CREATE TABLE settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
      )
    ''');

    // Default monthly limit Rp 2.500.000
    await db.insert(
      'settings',
      {'key': 'monthly_limit', 'value': '2500000'},
      conflictAlgorithm: ConflictAlgorithm.replace,
    );

    final demoNow = DateTime.now();
    final seedData = [
      Expense(
        name: 'Gaji Bulanan',
        amount: 5000000,
        category: ExpenseCategory.lainnya,
        incomeCategory: IncomeCategory.gaji,
        type: TransactionType.income,
        date: DateTime(demoNow.year, demoNow.month, 1),
        notes: 'Transfer gaji kantor',
      ),
      Expense(
        name: 'Makan Siang',
        amount: 35000,
        category: ExpenseCategory.makanan,
        type: TransactionType.expense,
        date: DateTime(demoNow.year, demoNow.month, demoNow.day - 1),
        notes: 'Nasi ayam dan minuman',
      ),
      Expense(
        name: 'Bensin',
        amount: 50000,
        category: ExpenseCategory.transportasi,
        type: TransactionType.expense,
        date: DateTime(demoNow.year, demoNow.month, demoNow.day - 3),
        notes: 'Isi bensin motor',
      ),
      Expense(
        name: 'Belanja',
        amount: 120000,
        category: ExpenseCategory.belanja,
        type: TransactionType.expense,
        date: DateTime(demoNow.year, demoNow.month, demoNow.day - 5),
        notes: 'Kebutuhan rumah tangga',
      ),
    ];

    for (final expense in seedData) {
      await db.insert('expenses', expense.toMap());
    }
  }

  Future<void> _onUpgrade(Database db, int oldVersion, int newVersion) async {
    if (oldVersion < 2) {
      await db.execute(
        "ALTER TABLE expenses ADD COLUMN type TEXT NOT NULL DEFAULT 'expense'",
      );
      await db.execute('''
        CREATE TABLE IF NOT EXISTS settings (
          key TEXT PRIMARY KEY,
          value TEXT NOT NULL
        )
      ''');
      await db.insert(
        'settings',
        {'key': 'monthly_limit', 'value': '2500000'},
        conflictAlgorithm: ConflictAlgorithm.ignore,
      );
    }
  }

  Future<int> insertExpense(Expense expense) async {
    final db = await database;
    return db.insert('expenses', expense.toMap());
  }

  Future<int> updateExpense(Expense expense) async {
    final db = await database;
    return db.update(
      'expenses',
      expense.toMap()..remove('id'),
      where: 'id = ?',
      whereArgs: [expense.id],
    );
  }

  Future<List<Expense>> fetchExpenses({
    DateTime? startDate,
    DateTime? endDate,
  }) async {
    final db = await database;
    final conditions = <String>[];
    final args = <Object>[];

    if (startDate != null) {
      conditions.add('date >= ?');
      args.add(startDate.millisecondsSinceEpoch);
    }

    if (endDate != null) {
      conditions.add('date <= ?');
      args.add(endDate.millisecondsSinceEpoch);
    }

    final query =
        'SELECT * FROM expenses${conditions.isNotEmpty ? ' WHERE ${conditions.join(' AND ')}' : ''} ORDER BY date DESC, id DESC';

    final result = await db.rawQuery(query, args);
    return result.map((row) => Expense.fromMap(row)).toList();
  }

  Future<int> deleteExpense(int id) async {
    final db = await database;
    return db.delete('expenses', where: 'id = ?', whereArgs: [id]);
  }

  Future<double> getTotalAmount({
    DateTime? startDate,
    DateTime? endDate,
    TransactionType? type,
  }) async {
    final db = await database;
    final conditions = <String>[];
    final args = <Object>[];

    if (startDate != null) {
      conditions.add('date >= ?');
      args.add(startDate.millisecondsSinceEpoch);
    }

    if (endDate != null) {
      conditions.add('date <= ?');
      args.add(endDate.millisecondsSinceEpoch);
    }

    if (type != null) {
      conditions.add('type = ?');
      args.add(type.name);
    }

    final query =
        'SELECT COALESCE(SUM(amount), 0) as total FROM expenses${conditions.isNotEmpty ? ' WHERE ${conditions.join(' AND ')}' : ''}';

    final result = await db.rawQuery(query, args);
    final total = result.first['total'] as num? ?? 0;
    return total.toDouble();
  }

  Future<void> setSetting(String key, String value) async {
    final db = await database;
    await db.insert(
      'settings',
      {'key': key, 'value': value},
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  Future<String?> getSetting(String key) async {
    final db = await database;
    final res = await db.query(
      'settings',
      where: 'key = ?',
      whereArgs: [key],
      limit: 1,
    );
    if (res.isNotEmpty) {
      return res.first['value'] as String?;
    }
    return null;
  }
}
