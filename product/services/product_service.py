from product.repositories.product_repository import ProductRepository


class ProductService:

    @staticmethod
    def list_products():

        return ProductRepository.get_all()

    @staticmethod
    def create_product(data):

        return ProductRepository.create(data)

    @staticmethod
    def update_product(product_id, data):

        product = ProductRepository.get_by_id(product_id)

        if not product:
            return None

        return ProductRepository.update(product, data)

    @staticmethod
    def delete_product(product_id):

        product = ProductRepository.get_by_id(product_id)

        if not product:
            return False

        ProductRepository.delete(product)

        return True