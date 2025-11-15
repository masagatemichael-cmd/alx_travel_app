from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_overview(request):
    """
    API Overview
    """
    api_urls = {
        'Admin Panel': '/admin/',
        'Swagger Documentation': '/swagger/',
        'ReDoc Documentation': '/redoc/',
        'Listings API': '/api/listings/',
    }
    return Response(api_urls)