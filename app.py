"""
Bug Pattern Analyzer System
Flask application for bug tracking and analysis
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
from models import init_db, add_bug, get_all_bugs, get_bugs_by_module, get_bugs_by_severity, get_bug_count
from analysis import (
    detect_module_from_description,
    detect_severity_from_description,
    get_most_common_bugs,
    get_module_distribution,
    get_severity_distribution,
    get_bug_trends_over_time,
    get_analytics_summary
)


app = Flask(__name__)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


@app.before_request
def before_request():
    """Initialize database if needed"""
    init_db()


@app.route('/')
def index():
    """Home page with bug submission form"""
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit_bug():
    """Handle bug form submission"""
    try:
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        module = request.form.get('module', '').strip()
        severity = request.form.get('severity', '').strip()
        
        # Validation
        if not title or not description:
            return jsonify({'success': False, 'message': 'Title and description are required'}), 400
        
        # Auto-detect module if not provided
        if not module or module == 'auto':
            module = detect_module_from_description(description)
        
        # Auto-detect severity if not provided
        if not severity or severity == 'auto':
            severity = detect_severity_from_description(description)
        
        # Validate severity
        if severity not in ['Low', 'Medium', 'High']:
            severity = 'Medium'
        
        # Add bug to database
        bug_id = add_bug(title, description, module, severity)
        
        return jsonify({
            'success': True,
            'message': f'Bug #{bug_id} submitted successfully!',
            'bug_id': bug_id
        }), 201
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500


@app.route('/bugs')
def bugs_list():
    """Display all bugs with filtering"""
    module_filter = request.args.get('module', '')
    severity_filter = request.args.get('severity', '')
    
    # Get bugs based on filters
    if module_filter:
        bugs = get_bugs_by_module(module_filter)
    elif severity_filter:
        bugs = get_bugs_by_severity(severity_filter)
    else:
        bugs = get_all_bugs()
    
    # Get unique modules and severities for filter options
    all_bugs = get_all_bugs()
    modules = sorted(set(bug['module'] for bug in all_bugs))
    severities = ['Low', 'Medium', 'High']
    
    return render_template(
        'bugs.html',
        bugs=bugs,
        modules=modules,
        severities=severities,
        selected_module=module_filter,
        selected_severity=severity_filter,
        total_bugs=len(bugs)
    )


@app.route('/dashboard')
def dashboard():
    """Analytics dashboard"""
    analytics = get_analytics_summary()
    
    # Prepare data for charts
    module_data = analytics['module_distribution']
    severity_data = analytics['severity_distribution']
    trends_data = analytics['trends']
    
    # Convert to JSON for Chart.js
    module_labels = list(module_data.keys())
    module_values = list(module_data.values())
    
    severity_labels = list(severity_data.keys())
    severity_values = list(severity_data.values())
    
    trend_labels = list(trends_data.keys())
    trend_values = list(trends_data.values())
    
    # Common bugs
    common_bugs = analytics['common_bugs']
    common_bug_labels = [bug[0] for bug in common_bugs]
    common_bug_counts = [bug[1] for bug in common_bugs]
    
    return render_template(
        'dashboard.html',
        total_bugs=analytics['total_bugs'],
        high_severity=analytics['high_severity_count'],
        medium_severity=analytics['medium_severity_count'],
        low_severity=analytics['low_severity_count'],
        module_labels=json.dumps(module_labels),
        module_values=json.dumps(module_values),
        severity_labels=json.dumps(severity_labels),
        severity_values=json.dumps(severity_values),
        trend_labels=json.dumps(trend_labels),
        trend_values=json.dumps(trend_values),
        common_bug_labels=json.dumps(common_bug_labels),
        common_bug_counts=json.dumps(common_bug_counts)
    )


@app.route('/api/stats')
def get_stats():
    """API endpoint for statistics"""
    return jsonify(get_analytics_summary())


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
