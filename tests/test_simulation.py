import unittest


def preview(order):
    if order is None:
        return '列表中'
    required = ('price', 'pickup_km', 'trip_km')
    if any(k not in order for k in required):
        return '字段缺失'
    return '核对'


class SimulationTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(preview(None), '列表中')

    def test_missing(self):
        self.assertEqual(preview({'price': 108.1}), '字段缺失')

    def test_complete(self):
        self.assertEqual(preview({'price': 108.1, 'pickup_km': 4.3, 'trip_km': 105.8}), '核对')


if __name__ == '__main__':
    unittest.main()
