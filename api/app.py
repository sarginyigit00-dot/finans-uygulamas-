#!/usr/bin/env python3
"""
Ajan Sistemi - Web API
======================
Flask-based REST API for managing and executing agents

Endpoints:
- GET  /api/agents - List all agents
- POST /api/agents/{agent_id}/execute - Execute an agent
- GET  /api/agents/{agent_id}/status - Get agent status
- GET  /api/health - Health check
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from datetime import datetime
import json
import sys
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from ajan1_web_scraper import WebScraperAgent
from ajan2_file_processor import FileProcessorAgent
from ajan3_api_tester import APITesterAgent
from ajan4_database_manager import DatabaseManagerAgent
from ajan5_report_generator import ReportGeneratorAgent

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[API] %(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'api_log_{datetime.now().strftime("%Y%m%d")}.txt'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Agent registry
AGENTS = {
    'ajan1': {
        'name': 'Web Scraper & Data Collection',
        'description': 'Web scraping, API calls, data extraction',
        'icon': '🕷️',
        'class': WebScraperAgent
    },
    'ajan2': {
        'name': 'File Processor & Analysis',
        'description': 'File processing, format conversion, text analysis',
        'icon': '📁',
        'class': FileProcessorAgent
    },
    'ajan3': {
        'name': 'API Tester & Integration',
        'description': 'API testing, load testing, monitoring',
        'icon': '🔌',
        'class': APITesterAgent
    },
    'ajan4': {
        'name': 'Database Manager',
        'description': 'Database management, backup, queries',
        'icon': '🗄️',
        'class': DatabaseManagerAgent
    },
    'ajan5': {
        'name': 'Report Generator',
        'description': 'HTML/Markdown reports, dashboards',
        'icon': '📊',
        'class': ReportGeneratorAgent
    }
}


@app.route('/')
def index():
    """Root endpoint - API info"""
    return jsonify({
        'name': 'Ajan Sistemi API',
        'version': '1.0.0',
        'description': '5 specialized Python agents as REST API',
        'endpoints': {
            'GET /api/agents': 'List all agents',
            'POST /api/agents/{agent_id}/execute': 'Execute an agent',
            'GET /api/agents/{agent_id}/status': 'Get agent status',
            'GET /api/health': 'Health check'
        },
        'agents': list(AGENTS.keys()),
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'agents_available': len(AGENTS)
    })


@app.route('/api/agents')
def list_agents():
    """List all available agents"""
    agents_info = {}
    for agent_id, info in AGENTS.items():
        agents_info[agent_id] = {
            'name': info['name'],
            'description': info['description'],
            'icon': info['icon'],
            'endpoint': f'/api/agents/{agent_id}/execute'
        }

    return jsonify({
        'agents': agents_info,
        'total': len(agents_info),
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/agents/<agent_id>/status')
def agent_status(agent_id):
    """Get agent status and info"""
    if agent_id not in AGENTS:
        return jsonify({'error': 'Agent not found'}), 404

    agent_info = AGENTS[agent_id]

    return jsonify({
        'agent_id': agent_id,
        'name': agent_info['name'],
        'description': agent_info['description'],
        'icon': agent_info['icon'],
        'status': 'available',
        'timestamp': datetime.now().isoformat()
    })


# ============================================================================
# AJAN 1 - Web Scraper Endpoints
# ============================================================================

@app.route('/api/agents/ajan1/execute', methods=['POST'])
def execute_ajan1():
    """Execute Ajan 1 - Web Scraper"""
    try:
        data = request.get_json()
        action = data.get('action')

        agent = WebScraperAgent()

        if action == 'fetch_json':
            url = data.get('url')
            if not url:
                return jsonify({'error': 'URL required'}), 400

            result = agent.fetch_json_api(url)
            return jsonify({
                'success': True,
                'agent': 'ajan1',
                'action': action,
                'data': result,
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'extract_links':
            url = data.get('url')
            if not url:
                return jsonify({'error': 'URL required'}), 400

            links = agent.extract_links(url)
            return jsonify({
                'success': True,
                'agent': 'ajan1',
                'action': action,
                'links': links,
                'total': len(links),
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'extract_text':
            url = data.get('url')
            selector = data.get('selector')
            if not url:
                return jsonify({'error': 'URL required'}), 400

            text = agent.extract_text(url, selector)
            return jsonify({
                'success': True,
                'agent': 'ajan1',
                'action': action,
                'text': text[:1000],  # Limit response size
                'full_length': len(text),
                'timestamp': datetime.now().isoformat()
            })

        else:
            return jsonify({'error': 'Invalid action'}), 400

    except Exception as e:
        logger.error(f"Ajan1 error: {e}")
        return jsonify({'error': str(e)}), 500


# ============================================================================
# AJAN 2 - File Processor Endpoints
# ============================================================================

@app.route('/api/agents/ajan2/execute', methods=['POST'])
def execute_ajan2():
    """Execute Ajan 2 - File Processor"""
    try:
        data = request.get_json()
        action = data.get('action')

        agent = FileProcessorAgent()

        if action == 'scan_directory':
            path = data.get('path', '.')
            extension = data.get('extension')

            files = agent.scan_directory(path, extension)
            return jsonify({
                'success': True,
                'agent': 'ajan2',
                'action': action,
                'files': [str(f) for f in files[:100]],  # Limit to 100
                'total': len(files),
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'analyze_text':
            filepath = data.get('filepath')
            if not filepath:
                return jsonify({'error': 'filepath required'}), 400

            analysis = agent.analyze_text_file(filepath)
            return jsonify({
                'success': True,
                'agent': 'ajan2',
                'action': action,
                'analysis': analysis,
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'convert_csv_to_json':
            csv_file = data.get('csv_file')
            if not csv_file:
                return jsonify({'error': 'csv_file required'}), 400

            json_file = agent.convert_csv_to_json(csv_file)
            return jsonify({
                'success': True,
                'agent': 'ajan2',
                'action': action,
                'output_file': str(json_file),
                'timestamp': datetime.now().isoformat()
            })

        else:
            return jsonify({'error': 'Invalid action'}), 400

    except Exception as e:
        logger.error(f"Ajan2 error: {e}")
        return jsonify({'error': str(e)}), 500


# ============================================================================
# AJAN 3 - API Tester Endpoints
# ============================================================================

@app.route('/api/agents/ajan3/execute', methods=['POST'])
def execute_ajan3():
    """Execute Ajan 3 - API Tester"""
    try:
        data = request.get_json()
        action = data.get('action')

        base_url = data.get('base_url', '')
        agent = APITesterAgent(base_url=base_url)

        if action == 'test_endpoint':
            method = data.get('method', 'GET')
            endpoint = data.get('endpoint', '/')
            expected_status = data.get('expected_status', 200)

            result = agent.test_endpoint(method, endpoint, expected_status)
            return jsonify({
                'success': True,
                'agent': 'ajan3',
                'action': action,
                'result': result,
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'load_test':
            method = data.get('method', 'GET')
            endpoint = data.get('endpoint', '/')
            num_requests = data.get('num_requests', 10)
            concurrent = data.get('concurrent', 5)

            stats = agent.load_test(method, endpoint, num_requests, concurrent)
            return jsonify({
                'success': True,
                'agent': 'ajan3',
                'action': action,
                'stats': stats,
                'timestamp': datetime.now().isoformat()
            })

        else:
            return jsonify({'error': 'Invalid action'}), 400

    except Exception as e:
        logger.error(f"Ajan3 error: {e}")
        return jsonify({'error': str(e)}), 500


# ============================================================================
# AJAN 4 - Database Manager Endpoints
# ============================================================================

@app.route('/api/agents/ajan4/execute', methods=['POST'])
def execute_ajan4():
    """Execute Ajan 4 - Database Manager"""
    try:
        data = request.get_json()
        action = data.get('action')

        db_path = data.get('db_path', 'default.db')
        agent = DatabaseManagerAgent(db_path=db_path)
        agent.connect()

        if action == 'execute_query':
            query = data.get('query')
            if not query:
                return jsonify({'error': 'query required'}), 400

            result = agent.execute_query(query)
            agent.disconnect()

            return jsonify({
                'success': True,
                'agent': 'ajan4',
                'action': action,
                'result': result,
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'get_tables':
            tables = agent.get_tables()
            agent.disconnect()

            return jsonify({
                'success': True,
                'agent': 'ajan4',
                'action': action,
                'tables': tables,
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'backup':
            backup_file = agent.backup_database()
            agent.disconnect()

            return jsonify({
                'success': True,
                'agent': 'ajan4',
                'action': action,
                'backup_file': backup_file,
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'analyze':
            analysis = agent.analyze_database()
            agent.disconnect()

            return jsonify({
                'success': True,
                'agent': 'ajan4',
                'action': action,
                'analysis': analysis,
                'timestamp': datetime.now().isoformat()
            })

        else:
            agent.disconnect()
            return jsonify({'error': 'Invalid action'}), 400

    except Exception as e:
        logger.error(f"Ajan4 error: {e}")
        return jsonify({'error': str(e)}), 500


# ============================================================================
# AJAN 5 - Report Generator Endpoints
# ============================================================================

@app.route('/api/agents/ajan5/execute', methods=['POST'])
def execute_ajan5():
    """Execute Ajan 5 - Report Generator"""
    try:
        data = request.get_json()
        action = data.get('action')

        agent = ReportGeneratorAgent()

        if action == 'generate_html_report':
            title = data.get('title', 'Report')
            report_data = data.get('data', {})
            sections = data.get('sections', [])

            filepath = agent.generate_html_report(title, report_data, sections)
            return jsonify({
                'success': True,
                'agent': 'ajan5',
                'action': action,
                'report_file': str(filepath),
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'generate_markdown_report':
            title = data.get('title', 'Report')
            report_data = data.get('data', {})
            sections = data.get('sections', [])

            filepath = agent.generate_markdown_report(title, report_data, sections)
            return jsonify({
                'success': True,
                'agent': 'ajan5',
                'action': action,
                'report_file': str(filepath),
                'timestamp': datetime.now().isoformat()
            })

        elif action == 'create_dashboard':
            stats = data.get('stats', [])

            filepath = agent.create_dashboard_html(stats)
            return jsonify({
                'success': True,
                'agent': 'ajan5',
                'action': action,
                'dashboard_file': str(filepath),
                'timestamp': datetime.now().isoformat()
            })

        else:
            return jsonify({'error': 'Invalid action'}), 400

    except Exception as e:
        logger.error(f"Ajan5 error: {e}")
        return jsonify({'error': str(e)}), 500


# ============================================================================
# Error Handlers
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


# ============================================================================
# Main
# ============================================================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False') == 'True'

    logger.info(f"Starting Ajan Sistemi API on port {port}")
    logger.info(f"Debug mode: {debug}")

    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
