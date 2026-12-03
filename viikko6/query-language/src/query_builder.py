from matchers import And, All, PlaysIn, HasAtLeast, HasFewerThan, Or

class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = tuple(matchers)

    def build(self):
        if not self._matchers:
            return All()
        
        return And(*self._matchers)

    def plays_in(self, team):
        return QueryBuilder((*self._matchers, PlaysIn(team)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder((*self._matchers, HasFewerThan(value, attr)))

    def has_at_least(self, value, attr):
        return QueryBuilder((*self._matchers, HasAtLeast(value, attr)))

    def one_of(self, *queries):
        alternatives = Or(*(query.build() for query in queries))
        return QueryBuilder((*self._matchers, alternatives))
