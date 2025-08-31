from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

from .models import *
from .serializers import *

@api_view(['GET'])
def get_user_data(request, user_id):
    try:
        # Fetch the user
        user = CustomUser.objects.get(id=user_id)
        user_serializer = UserSerializer(user)

        # Get categories created by the user
        categories = UserCategory.objects.filter(user_id=user_id)
        category_serializer = UserCategorySerializer(categories, many=True)

        # Get category IDs
        category_ids = [category.id for category in categories]

        # Get products that are mapped with the categories created by the user
        # and also filter products by the user_id
        products = UserProducts.objects.filter(category_id__in=category_ids, user_id=user_id)
        product_serializer = UserProductsSerializer(products, many=True)

        # Return both categories and products in a single response
        response_data = {
            'user': user_serializer.data,
            'categories': category_serializer.data,
            'products': product_serializer.data
        }
        return Response(response_data, status=status.HTTP_200_OK)

    except CustomUser.DoesNotExist:
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



# views to get category

@api_view(['GET'])
def category(request):
    data = Category.objects.all()
    serializer = CategorySerializer(data,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

# views to get products

@api_view(['GET'])
def product(request):
    data = UserProducts.objects.all()
    serializer = ProductSerializer(data,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

#views to get products based on category id
@api_view(['GET'])
def product_id(request,id):
    data = UserProducts.objects.filter(category_id=id)
    serializer = UserProductsSerializer(data,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK) 

@api_view(['GET'])
def categories_products(request):
    categories = Category.objects.all()
    category_serializer = CategorySerializer(categories, many=True)

        # Get category IDs
    category_ids = [category.id for category in categories]

        # Get products that are mapped with the categories created by the user
        # and also filter products by the user_id
    products = Product.objects.filter(category_id__in=category_ids)
    product_serializer = ProductSerializer(products, many=True)

        # Return both categories and products in a single response
    response_data = {
            
            # 'categories': category_serializer.data,
            'products': product_serializer.data
        }
    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def create_user_category(request):
    serializer = CategorySerializer(data=request.data)
    
    # Validate the input data
    if serializer.is_valid():
        serializer.save()  # Save to the database
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    # Return validation errors if any
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
def create_user_products(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()  # Save the product to the database
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)