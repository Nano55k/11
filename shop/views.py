from rest_framework.response import Response
from rest_framework.views import APIView

class ProductListCreateView(APIView):
    def get(self, request):
        return Response({"message": "Product list works!"})

class ProductDetailUpdateDeleteView(APIView):
    def get(self, request, pk):
        return Response({"message": f"Product {pk} detail works!"})

class CategoryListView(APIView):
    def get(self, request):
        return Response({"message": "Category list works!"})

class ReviewListCreateView(APIView):
    def get(self, request, product_id):
        return Response({"message": f"Reviews for product {product_id} work!"})