import 'package:flutter/material.dart';
import 'api_service.dart';

void main() {
  runApp(const HousePriceApp());
}

class HousePriceApp extends StatelessWidget {
  const HousePriceApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'House Price Predictor',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF2E7D32)),
        useMaterial3: true,
        inputDecorationTheme: const InputDecorationTheme(
          border: OutlineInputBorder(),
          filled: true,
        ),
      ),
      home: const PredictorPage(),
    );
  }
}

class PredictorPage extends StatefulWidget {
  const PredictorPage({super.key});

  @override
  State<PredictorPage> createState() => _PredictorPageState();
}

class _PredictorPageState extends State<PredictorPage> {
  final _formKey = GlobalKey<FormState>();
  final _api = HousePriceApiService();

  final _areaController = TextEditingController(text: '7000');

  int _bedrooms = 3;
  int _bathrooms = 2;
  int _stories = 2;
  int _parking = 1;
  bool _mainroad = true;
  bool _guestroom = false;
  bool _basement = false;
  bool _hotwaterheating = false;
  bool _airconditioning = false;
  bool _prefarea = false;
  String _furnishingstatus = 'semi-furnished';

  bool _loading = false;
  String? _error;
  PredictionResult? _result;

  final _numberFormat = _SimpleCurrencyFormatter();

  Future<void> _predict() async {
    if (!_formKey.currentState!.validate()) return;

    setState(() {
      _loading = true;
      _error = null;
      _result = null;
    });

    try {
      final features = {
        'area': double.parse(_areaController.text),
        'bedrooms': _bedrooms,
        'bathrooms': _bathrooms,
        'stories': _stories,
        'mainroad': _mainroad ? 'yes' : 'no',
        'guestroom': _guestroom ? 'yes' : 'no',
        'basement': _basement ? 'yes' : 'no',
        'hotwaterheating': _hotwaterheating ? 'yes' : 'no',
        'airconditioning': _airconditioning ? 'yes' : 'no',
        'parking': _parking,
        'prefarea': _prefarea ? 'yes' : 'no',
        'furnishingstatus': _furnishingstatus,
      };

      final result = await _api.predictPrice(features);
      setState(() => _result = result);
    } on ApiException catch (e) {
      setState(() => _error = e.message);
    } finally {
      setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('House Price Predictor'),
        centerTitle: true,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                if (_result != null) _buildResultCard(),
                if (_error != null) _buildErrorCard(),
                const SizedBox(height: 8),
                TextFormField(
                  controller: _areaController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: 'Area (sq. ft.)',
                    prefixIcon: Icon(Icons.square_foot),
                  ),
                  validator: (v) {
                    if (v == null || v.isEmpty) return 'Enter area';
                    final n = double.tryParse(v);
                    if (n == null || n <= 0) return 'Enter a valid area';
                    return null;
                  },
                ),
                const SizedBox(height: 16),
                _buildStepperRow('Bedrooms', _bedrooms, 1, 10,
                    (v) => setState(() => _bedrooms = v)),
                _buildStepperRow('Bathrooms', _bathrooms, 1, 6,
                    (v) => setState(() => _bathrooms = v)),
                _buildStepperRow('Stories', _stories, 1, 5,
                    (v) => setState(() => _stories = v)),
                _buildStepperRow('Parking spots', _parking, 0, 5,
                    (v) => setState(() => _parking = v)),
                const SizedBox(height: 8),
                DropdownButtonFormField<String>(
                  value: _furnishingstatus,
                  decoration: const InputDecoration(
                    labelText: 'Furnishing status',
                    prefixIcon: Icon(Icons.chair_alt),
                  ),
                  items: const [
                    DropdownMenuItem(value: 'furnished', child: Text('Furnished')),
                    DropdownMenuItem(
                        value: 'semi-furnished', child: Text('Semi-furnished')),
                    DropdownMenuItem(
                        value: 'unfurnished', child: Text('Unfurnished')),
                  ],
                  onChanged: (v) => setState(() => _furnishingstatus = v!),
                ),
                const SizedBox(height: 16),
                Text('Amenities', style: Theme.of(context).textTheme.titleMedium),
                _buildSwitch('On main road', _mainroad,
                    (v) => setState(() => _mainroad = v)),
                _buildSwitch('Guest room', _guestroom,
                    (v) => setState(() => _guestroom = v)),
                _buildSwitch('Basement', _basement,
                    (v) => setState(() => _basement = v)),
                _buildSwitch('Hot water heating', _hotwaterheating,
                    (v) => setState(() => _hotwaterheating = v)),
                _buildSwitch('Air conditioning', _airconditioning,
                    (v) => setState(() => _airconditioning = v)),
                _buildSwitch('Preferred area', _prefarea,
                    (v) => setState(() => _prefarea = v)),
                const SizedBox(height: 24),
                FilledButton.icon(
                  onPressed: _loading ? null : _predict,
                  icon: _loading
                      ? const SizedBox(
                          width: 18,
                          height: 18,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Icon(Icons.home_work),
                  label: Text(_loading ? 'Predicting...' : 'Predict Price'),
                  style: FilledButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 16),
                  ),
                ),
                const SizedBox(height: 24),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildResultCard() {
    return Card(
      color: Theme.of(context).colorScheme.primaryContainer,
      margin: const EdgeInsets.only(bottom: 16),
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Estimated Price',
                style: Theme.of(context).textTheme.labelLarge),
            const SizedBox(height: 4),
            Text(
              _numberFormat.format(_result!.predictedPrice, _result!.currency),
              style: Theme.of(context)
                  .textTheme
                  .headlineMedium
                  ?.copyWith(fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 4),
            Text('Model: ${_result!.model}',
                style: Theme.of(context).textTheme.bodySmall),
          ],
        ),
      ),
    );
  }

  Widget _buildErrorCard() {
    return Card(
      color: Theme.of(context).colorScheme.errorContainer,
      margin: const EdgeInsets.only(bottom: 16),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Row(
          children: [
            Icon(Icons.error_outline,
                color: Theme.of(context).colorScheme.onErrorContainer),
            const SizedBox(width: 12),
            Expanded(child: Text(_error!)),
          ],
        ),
      ),
    );
  }

  Widget _buildStepperRow(
      String label, int value, int min, int max, ValueChanged<int> onChanged) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Row(
        children: [
          Expanded(child: Text(label)),
          IconButton.filledTonal(
            icon: const Icon(Icons.remove),
            onPressed: value > min ? () => onChanged(value - 1) : null,
          ),
          SizedBox(
            width: 36,
            child: Text('$value',
                textAlign: TextAlign.center,
                style: const TextStyle(fontWeight: FontWeight.bold)),
          ),
          IconButton.filledTonal(
            icon: const Icon(Icons.add),
            onPressed: value < max ? () => onChanged(value + 1) : null,
          ),
        ],
      ),
    );
  }

  Widget _buildSwitch(String label, bool value, ValueChanged<bool> onChanged) {
    return SwitchListTile(
      contentPadding: EdgeInsets.zero,
      title: Text(label),
      value: value,
      onChanged: onChanged,
    );
  }

  @override
  void dispose() {
    _areaController.dispose();
    super.dispose();
  }
}

class _SimpleCurrencyFormatter {
  String format(double value, String currency) {
    final rounded = value.round();
    final str = rounded.toString();
    final buffer = StringBuffer();
    for (int i = 0; i < str.length; i++) {
      if (i > 0 && (str.length - i) % 3 == 0) buffer.write(',');
      buffer.write(str[i]);
    }
    return '$currency ${buffer.toString()}';
  }
}
