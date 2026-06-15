import json

from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from product.services.product_service import ProductService


@method_decorator(csrf_exempt, name='dispatch')
class ProductController(View):

    def get(self, request):

        products = ProductService.list_products()

        data = []

        for product in products:

            data.append({
                "id": product.id,
                "name": product.name,
                "description": product.description,
                "price": product.price
            })

        return JsonResponse(
            data,
            safe=False
        )

    def post(self, request):

        try:
            body = json.loads(request.body)
        except Exception:
            return JsonResponse({"message": "Corps de requête invalide"}, status=400)

        # sanitize/normalize data
        name = body.get("name", "").strip()
        description = body.get("description", "").strip()
        price_raw = body.get("price")

        # validation
        if not name:
            return JsonResponse({"message": "Le nom du produit est requis"}, status=400)

        try:
            price = float(price_raw) if price_raw is not None else 0
        except (ValueError, TypeError):
            return JsonResponse({"message": "Le prix doit être un nombre valide"}, status=400)

        if price < 0:
            return JsonResponse({"message": "Le prix ne peut pas être négatif"}, status=400)

        data = {
            "name": name,
            "description": description,
            "price": price
        }

        product = ProductService.create_product(data)

        return JsonResponse({
            "message": "Produit ajouté",
            "id": product.id
        })

    def put(self, request, product_id):

        try:
            body = json.loads(request.body)
        except Exception:
            return JsonResponse({"message": "Corps de requête invalide"}, status=400)

        # validation
        if "name" in body and not body.get("name", "").strip():
            return JsonResponse({"message": "Le nom du produit ne peut pas être vide"}, status=400)

        if "price" in body:
            try:
                price = float(body.get("price"))
            except (ValueError, TypeError):
                return JsonResponse({"message": "Le prix doit être un nombre valide"}, status=400)

            if price < 0:
                return JsonResponse({"message": "Le prix ne peut pas être négatif"}, status=400)

        product = ProductService.update_product(
            product_id,
            body
        )

        if not product:
            return JsonResponse(
                {"message": "Produit introuvable"},
                status=404
            )

        return JsonResponse({
            "message": "Produit modifié"
        })

    def delete(self, request, product_id):

        result = ProductService.delete_product(
            product_id
        )

        if not result:
            return JsonResponse(
                {"message": "Produit introuvable"},
                status=404
            )

        return JsonResponse({
            "message": "Produit supprimé"
        })