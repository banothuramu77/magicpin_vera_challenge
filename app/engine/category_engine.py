from app.engine.category_rules import CATEGORY_RULES


class CategoryEngine:

    def get_rule(self, category):

        return CATEGORY_RULES.get(
            category,
            {}
        )


category_engine = CategoryEngine()