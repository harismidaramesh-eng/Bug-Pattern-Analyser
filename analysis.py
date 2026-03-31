"""
Analysis Engine for Bug Pattern Analyzer
Provides analytical functions to identify trends and patterns
"""

from collections import Counter
from datetime import datetime, timedelta
import re
from models import get_all_bugs


# Keywords for auto-detection of modules
MODULE_KEYWORDS = {
    'UI': ['button', 'click', 'display', 'render', 'ui', 'interface', 'visual', 'layout', 'css', 'style'],
    'Backend': ['server', 'api', 'request', 'response', 'endpoint', 'service', 'auth', 'session', 'logic'],
    'Database': ['database', 'db', 'query', 'sql', 'table', 'data', 'record', 'connection', 'schema'],
    'API': ['api', 'rest', 'endpoint', 'request', 'response', 'json', 'xml', 'protocol', 'http']
}

SEVERITY_KEYWORDS = {
    'High': ['crash', 'error', 'critical', 'fail', 'broken', 'blocked', 'urgent', 'loss', 'corrupt'],
    'Medium': ['issue', 'problem', 'bug', 'slow', 'delay', 'incorrect', 'missing', 'unexpected'],
    'Low': ['typo', 'minor', 'cosmetic', 'formatting', 'small', 'trivial']
}


def detect_module_from_description(description):
    """
    Auto-detect module from description keywords
    
    Args:
        description (str): Bug description text
    
    Returns:
        str: Detected module or 'General'
    """
    description_lower = description.lower()
    score = {}
    
    for module, keywords in MODULE_KEYWORDS.items():
        score[module] = sum(1 for keyword in keywords if keyword in description_lower)
    
    # Return module with highest score, or 'General' if no matches
    best_module = max(score, key=score.get)
    return best_module if score[best_module] > 0 else 'General'


def detect_severity_from_description(description):
    """
    Auto-suggest severity from description keywords
    
    Args:
        description (str): Bug description text
    
    Returns:
        str: Suggested severity level
    """
    description_lower = description.lower()
    score = {}
    
    for severity, keywords in SEVERITY_KEYWORDS.items():
        score[severity] = sum(1 for keyword in keywords if keyword in description_lower)
    
    # Return severity with highest score, or 'Medium' as default
    best_severity = max(score, key=score.get)
    return best_severity if score[best_severity] > 0 else 'Medium'


def get_most_common_bugs(limit=5):
    """
    Get the most common/recurring bug keywords
    
    Args:
        limit (int): Number of top bugs to return
    
    Returns:
        list: List of (keyword, count) tuples
    """
    bugs = get_all_bugs()
    
    # Extract words from titles and descriptions
    words = []
    for bug in bugs:
        # Clean and split title
        title_words = re.findall(r'\b\w{3,}\b', bug['title'].lower())
        words.extend(title_words)
        
        # Clean and split description
        desc_words = re.findall(r'\b\w{3,}\b', bug['description'].lower())
        words.extend(desc_words)
    
    # Count occurrences
    counter = Counter(words)
    
    # Filter out common stop words
    stop_words = {'the', 'and', 'for', 'with', 'from', 'that', 'this', 'have', 'not', 'but', 'are', 'was', 'been', 'can', 'its', 'your', 'their', 'when', 'error', 'bug', 'issue', 'problem'}
    filtered = [(word, count) for word, count in counter.most_common() if word not in stop_words]
    
    return filtered[:limit]


def get_module_distribution():
    """
    Get distribution of bugs across modules
    
    Returns:
        dict: Module names as keys, bug counts as values
    """
    bugs = get_all_bugs()
    distribution = Counter(bug['module'] for bug in bugs)
    return dict(distribution)


def get_severity_distribution():
    """
    Get distribution of bugs by severity level
    
    Returns:
        dict: Severity levels as keys, bug counts as values
    """
    bugs = get_all_bugs()
    distribution = Counter(bug['severity'] for bug in bugs)
    
    # Ensure all severity levels are represented
    default_distribution = {'Low': 0, 'Medium': 0, 'High': 0}
    default_distribution.update(distribution)
    return default_distribution


def get_bug_trends_over_time(days=30):
    """
    Get bug submission trends over the last N days
    
    Args:
        days (int): Number of days to analyze
    
    Returns:
        dict: Dates as keys, bug counts as values
    """
    bugs = get_all_bugs()
    trends = {}
    
    # Initialize all dates in range
    for i in range(days):
        date = (datetime.now() - timedelta(days=days-1-i)).date()
        trends[str(date)] = 0
    
    # Count bugs per day
    for bug in bugs:
        # Parse timestamp
        try:
            timestamp = datetime.fromisoformat(bug['timestamp'].replace('Z', '+00:00'))
            date = str(timestamp.date())
            if date in trends:
                trends[date] += 1
        except (ValueError, TypeError):
            pass
    
    return trends


def get_analytics_summary():
    """
    Get comprehensive analytics summary
    
    Returns:
        dict: Complete analytics data
    """
    bugs = get_all_bugs()
    
    return {
        'total_bugs': len(bugs),
        'module_distribution': get_module_distribution(),
        'severity_distribution': get_severity_distribution(),
        'trends': get_bug_trends_over_time(),
        'common_bugs': get_most_common_bugs(5),
        'high_severity_count': sum(1 for bug in bugs if bug['severity'] == 'High'),
        'medium_severity_count': sum(1 for bug in bugs if bug['severity'] == 'Medium'),
        'low_severity_count': sum(1 for bug in bugs if bug['severity'] == 'Low'),
    }
