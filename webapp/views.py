from django.shortcuts import render
import requests
import base64

# Create your views here.
def home(request):
    
    
    COLAB_API_URL = "https://latticed-obstruct-overlaid.ngrok-free.dev/predict"  # Replace with your actual Colab API endpoint
    context = {}
    
    if request.method == "POST":
        text_snippet = request.POST.get("article_text")
        uploaded_file = request.FILES.get("article_image")
        categories = ["politics", "sports", "business", "technology", "entertainment","food","education"]

        if text_snippet and uploaded_file:
            try:
                # Process the image to base64
                image_read = uploaded_file.read()
                image_base64 = base64.b64encode(image_read).decode('utf-8')
                
                payload = {
                    "text": text_snippet,
                    "image_base64": image_base64,
                    "categories": categories
                }
                
                # IMPORTANT 2: Add custom header to bypass the Ngrok landing page
                headers = {
                    # "ngrok-skip-browser-warning": "true",
                    "ngrok-skip-browser-warning": "69420"
                }
                
                print("Sending request to Colab...")
                response = requests.post(
                    COLAB_API_URL, 
                    json=payload, 
                    headers=headers, # <--- Injected Headers
                    timeout=45, 
                    verify=False
                )
                
                # Print server feedback to terminal for transparency
                print(f"Status Received: {response.status_code}")
                
                if response.status_code == 200:
                    response_data = response.json()
                    context["prediction"] = response_data.get("prediction")
                    context["probabilities"] = response_data.get("probabilities")
                    context["text_snippet"] = text_snippet
                else:
                    # Capture raw HTML responses without throwing an unhandled exception
                    context["error"] = f"Server Error {response.status_code}. Raw content output: {response.text[:200]}"
                    print(f"Error Body: {response.text}")
                    
            except Exception as e:
                context["error"] = f"Failed to execute pipeline: {str(e)}"
                
    return render(request, "home.html", context)