import google.generativeai as genai
import json
import pandas as pd
import os

class InvoiceAgent:
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
        # Using the cutting-edge Gemini 3 Flash model
        self.model = genai.GenerativeModel('gemini-3-flash-preview')

    def list_models(self):
        """Debug method to list available models"""
        try:
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    print(m.name)
        except Exception as e:
            print(f"Error listing models: {e}")

    def analyze_invoice(self, image_data):
        """
        Sends the image to Gemini and asks for structured JSON data.
        """
        prompt = """
        You are an expert AI Assistant specialized in accounting and invoice processing.
        Analyze this invoice image and extract the following data in standard JSON format:
        
        {
            "date": "YYYY-MM-DD",
            "vendor_name": "Store/Vendor Name",
            "total_amount": 0.00,
            "currency": "USD, INR, etc.",
            "category": "Choose one: Food, Travel, Office Supplies, Technology, Utilities, Other",
            "items": [
                {
                    "description": "Item name",
                    "qty": 1,
                    "price": 0.00
                }
            ],
            "tax_amount": 0.00
        }
        
        Ensure the output is pure JSON without any markdown formatting. If a field is missing, use null.
        """
        
        # Determine the mime type (assuming the image_data is an opened PIL Image or similar)
        # However, for simplicity with Streamlit's UploadedFile, we might just pass the bytes or the PIL image directly.
        # Gemini python SDK handles PIL images well.
        
        try:
            response = self.model.generate_content([prompt, image_data])
            return self.parse_response(response.text)
        except Exception as e:
            return {"error": f"API Error: {str(e)}"}

    def parse_response(self, response_text):
        """
        Clean up data.
        """
        try:
            # simple cleanup if the model adds markdown
            clean_text = response_text.replace("```json", "").replace("```", "").strip()
            data = json.loads(clean_text)
            return data
        except json.JSONDecodeError:
            return {"error": f"Failed to decode JSON. Response was: {response_text}"}

    def save_to_csv(self, data, filename="expenses.csv"):
        """
        Saves the structured data to a CSV file.
        """
        if not data:
            return False
            
        print(f"DEBUG: Saving data to {filename}...")
        try:
            # Create a DataFrame from the new data
            row = {
                "date": data.get("date"),
                "vendor_name": data.get("vendor_name"),
                "category": data.get("category"),
                "total_amount": data.get("total_amount"),
                "currency": data.get("currency"),
                "description": ", ".join([item['description'] for item in data.get('items', [])]) if data.get('items') else ""
            }
            
            df = pd.DataFrame([row])
            
            # Use absolute path to be safe
            abs_path = os.path.abspath(filename)
            print(f"DEBUG: Absolute path is {abs_path}")
            
            # Append to CSV
            if not os.path.exists(abs_path):
                df.to_csv(abs_path, index=False)
            else:
                df.to_csv(abs_path, mode='a', header=False, index=False)
                
            print("DEBUG: Save successful!")
            return True, "Success"
        except Exception as e:
            error_msg = str(e)
            print(f"DEBUG: Error saving CSV: {error_msg}")
            return False, error_msg
