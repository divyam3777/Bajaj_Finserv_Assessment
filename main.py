from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import logging
from typing import List, Dict, Any, Tuple

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Personal details
USER_ID = "divyam_sharma_28072003"
EMAIL = "divyamsharma2022@vitbhopal.ac.in"
ROLL_NUMBER = "22BSA10045"

class DataProcessor:
    """Class to handle data processing logic"""
    
    @staticmethod
    def is_single_digit_number(item: str) -> bool:
        """Check if item is a single digit number"""
        return item.isdigit() and len(item) == 1
    
    @staticmethod
    def is_multi_digit_number(item: str) -> bool:
        """Check if item is a multi-digit number"""
        return item.isdigit() and len(item) > 1
    
    @staticmethod
    def process_numeric_item(item: str, odd_numbers: List[str], even_numbers: List[str]) -> int:
        """Process numeric items and return their integer value"""
        try:
            num = int(item)
            if num % 2 == 0:
                even_numbers.append(item)
            else:
                odd_numbers.append(item)
            return num
        except ValueError:
            logger.warning(f"Could not convert '{item}' to integer")
            return 0
    
    @staticmethod
    def process_alphabetic_item(item: str, alphabets: List[str]) -> None:
        """Process alphabetic items"""
        alphabets.append(item.upper())
    
    @staticmethod
    def process_special_character(item: str, special_characters: List[str], 
                                alphabets: List[str], odd_numbers: List[str], 
                                even_numbers: List[str]) -> int:
        """Process special characters and mixed items"""
        numeric_sum = 0
        
        if re.search(r'[^a-zA-Z0-9]', item):
            special_characters.append(item)
        else:
            if any(c.isalpha() for c in item):
                alphabets.append(item.upper())
            elif item.isdigit():
                numeric_sum = DataProcessor.process_numeric_item(item, odd_numbers, even_numbers)
        
        return numeric_sum
    
    @staticmethod
    def create_concatenated_string(alphabets: List[str]) -> str:
        """Create concatenated string from alphabets in reverse order with alternating case"""
        if not alphabets:
            return ""
        
        all_chars = "".join(alphabets)
        
        reversed_chars = all_chars[::-1]
        concat_string = ""
        
        for i, char in enumerate(reversed_chars):
            if i % 2 == 0:
                concat_string += char.upper()
            else:
                concat_string += char.lower()
        
        return concat_string

def validate_request_data(data: Dict[str, Any]) -> Tuple[bool, str]:
    """Validate the incoming request data"""
    if not data:
        return False, "Request body is empty"
    
    if 'data' not in data:
        return False, "Missing 'data' field in request body"
    
    if not isinstance(data['data'], list):
        return False, "'data' field must be an array"
    
    if len(data['data']) == 0:
        return False, "'data' array cannot be empty"
    
    if len(data['data']) > 1000:
        return False, "'data' array too large (max 1000 items allowed)"
    
    return True, ""

def process_input_data(input_array: List[Any]) -> Dict[str, Any]:
    """Process the input array and return categorized data"""
    # Initialize arrays
    odd_numbers = []
    even_numbers = []
    alphabets = []
    special_characters = []
    total_sum = 0
    
    processor = DataProcessor()
    
    for item in input_array:
        try:
            item_str = str(item).strip()
            
            if not item_str:
                continue
            
            if processor.is_single_digit_number(item_str):
                total_sum += processor.process_numeric_item(item_str, odd_numbers, even_numbers)
            
            elif processor.is_multi_digit_number(item_str):
                total_sum += processor.process_numeric_item(item_str, odd_numbers, even_numbers)
            
            elif item_str.isalpha():
                processor.process_alphabetic_item(item_str, alphabets)
            
            else:
                total_sum += processor.process_special_character(
                    item_str, special_characters, alphabets, odd_numbers, even_numbers
                )
                
        except Exception as e:
            logger.warning(f"Error processing item '{item}': {str(e)}")
            continue
    
    concat_string = processor.create_concatenated_string(alphabets)
    
    return {
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": special_characters,
        "sum": str(total_sum),
        "concat_string": concat_string
    }

@app.route('/bfhl', methods=['POST'])
def process_data():
    """Main POST endpoint to process data according to BFHL requirements"""
    try:
        if not request.is_json:
            return jsonify({
                "is_success": False,
                "error": "Content-Type must be application/json"
            }), 400
        
        data = request.get_json()
        
        is_valid, error_message = validate_request_data(data)
        if not is_valid:
            return jsonify({
                "is_success": False,
                "error": error_message
            }), 400
        
        logger.info(f"Processing request with {len(data['data'])} items")
        
        processed_data = process_input_data(data['data'])
        
        # Prepare response
        response = {
            "is_success": True,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            **processed_data
        }
        
        logger.info("Request processed successfully")
        return jsonify(response), 200
    
    except ValueError as ve:
        logger.error(f"Validation error: {str(ve)}")
        return jsonify({
            "is_success": False,
            "error": f"Invalid data format: {str(ve)}"
        }), 400
    
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({
            "is_success": False,
            "error": "Internal server error occurred"
        }), 500

@app.route('/bfhl', methods=['GET'])
def get_operation_code():
    """GET method to return operation code as mentioned in BFHL requirements"""
    try:
        return jsonify({
            "operation_code": 1,
            "message": "BFHL API is operational"
        }), 200
    except Exception as e:
        logger.error(f"Error in GET endpoint: {str(e)}")
        return jsonify({
            "error": "Internal server error"
        }), 500

@app.route('/', methods=['GET'])
def home():
    """Basic home route with API information"""
    return jsonify({
        "message": "BFHL API is running",
        "version": "2.0",
        "endpoints": {
            "POST /bfhl": "Main data processing endpoint",
            "GET /bfhl": "Operation code endpoint"
        },
        "status": "healthy"
    }), 200

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        "status": "healthy",
        "message": "API is running normally"
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "is_success": False,
        "error": "Endpoint not found"
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return jsonify({
        "is_success": False,
        "error": "Method not allowed for this endpoint"
    }), 405

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({
        "is_success": False,
        "error": "Internal server error"
    }), 500

if __name__ == '__main__':
    import os
    
    # Get configuration from environment variables
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    PORT = int(os.getenv('FLASK_PORT', 8001))
    
    logger.info(f"Starting BFHL API server on {HOST}:{PORT}")
    logger.info(f"Debug mode: {DEBUG}")
    
    app.run(debug=DEBUG, host=HOST, port=PORT)