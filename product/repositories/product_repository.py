from product.models import Product
from django.db import transaction, connection


class ProductRepository:

    @staticmethod
    def get_all():
        return Product.objects.all()

    @staticmethod
    def get_by_id(product_id):
        return Product.objects.filter(id=product_id).first()

    @staticmethod
    def create(data):
        return Product.objects.create(**data)

    @staticmethod
    def update(product, data):

        product.name = data.get("name", product.name)
        product.description = data.get(
            "description",
            product.description
        )
        product.price = data.get(
            "price",
            product.price
        )

        product.save()

        return product

    @staticmethod
    def delete(product):
        """
        Delete a product and resequence IDs so they remain contiguous (1,2,3...).

        WARNING: Reassigning primary keys can break relations. Use only for
        simple local applications without foreign key dependencies.
        """

        with transaction.atomic():
            # Delete the product
            product.delete()

            # Fetch remaining products ordered by current id
            products = list(Product.objects.order_by('id'))

            # First pass: assign temporary negative ids to avoid conflicts
            for idx, p in enumerate(products, start=1):
                if p.id != idx:
                    Product.objects.filter(pk=p.id).update(id=-idx)

            # Second pass: assign correct sequential positive ids
            for idx in range(1, len(products) + 1):
                Product.objects.filter(pk=-idx).update(id=idx)

            # If using SQLite, update sqlite_sequence to the current max id
            try:
                with connection.cursor() as cursor:
                    table_name = Product._meta.db_table
                    cursor.execute(f"SELECT MAX(id) FROM {table_name}")
                    max_id = cursor.fetchone()[0] or 0
                    cursor.execute("UPDATE sqlite_sequence SET seq = ? WHERE name = ?", [max_id, table_name])
            except Exception:
                # ignore if not sqlite or if update fails
                pass

        return True