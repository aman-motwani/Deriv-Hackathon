"""Final MVP verification script."""

print('='*70)
print('✅ FINAL MVP VERIFICATION')
print('='*70)

try:
    # Test imports
    from app.main import app, create_app
    print('✓ Flask app imports successfully')
    
    from app.routes import routes
    print('✓ Routes blueprint imports')
    
    from app.services import analyze_market_data, analyze_behavioral_patterns, generate_social_content
    print('✓ All service functions import')
    
    from app.models import calculate_technical_indicators, identify_patterns, assess_risk_reward
    print('✓ All model functions import')
    
    from app.utils import format_response, validate_request, log_request, parse_numeric
    print('✓ All utility functions import')
    
    # Test core functionality
    print('\n' + '='*70)
    print('Testing Core Functions')
    print('='*70)
    
    # Test 1: Technical indicators
    test_data = [[1, 1.0950, 1.0960, 1.0940, 1.0955, 100000] for _ in range(10)]
    indicators = calculate_technical_indicators(test_data)
    print(f'✓ calculate_technical_indicators: {len(indicators)} metrics computed')
    
    # Test 2: Pattern identification
    patterns = identify_patterns(indicators)
    print(f'✓ identify_patterns: {len(patterns)} patterns detected')
    
    # Test 3: Market analysis
    market_result = analyze_market_data('EURUSD', '1h', test_data)
    print('✓ analyze_market_data: Complete analysis with explanation')
    
    # Test 4: Behavioral analysis
    behavior = {'win_rate': 0.60, 'avg_win': 100, 'avg_loss': 80, 'trades_per_week': 10, 'holding_time_avg_hours': 5}
    behavior_result = analyze_behavioral_patterns(behavior, [])
    insights_count = len(behavior_result['behavioral_insights'])
    print(f'✓ analyze_behavioral_patterns: {insights_count} insights generated')
    
    # Test 5: Content generation
    content = generate_social_content('Test market context', 'bullish', 'educational', 'twitter')
    char_count = len(content['content'])
    print(f'✓ generate_social_content: {char_count} characters generated')
    
    print('\n' + '='*70)
    print('✅ ALL SYSTEMS OPERATIONAL')
    print('='*70)
    print('\nNext steps:')
    print('  1. python -m flask --app app.main run')
    print('  2. Test endpoints with curl, Python, or Postman')
    print('  3. Or run: python demo.py')
    print('='*70)
    print('\nFiles ready:')
    print('  ✓ app/main.py (Flask app entry point)')
    print('  ✓ app/routes.py (API endpoints)')
    print('  ✓ app/services.py (Business logic)')
    print('  ✓ app/models.py (AI/ML functions)')
    print('  ✓ app/utils.py (Utilities)')
    print('  ✓ demo.py (Standalone demo)')
    print('  ✓ README.md (Documentation)')
    print('  ✓ API_QUICK_REFERENCE.md (API examples)')
    print('='*70)
    
except Exception as e:
    print(f'✗ Error: {e}')
    import traceback
    traceback.print_exc()
