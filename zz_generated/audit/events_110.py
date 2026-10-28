from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_product_query(records, limit=256, strict=False):
    """Load product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 81
        rec['entry_1'] = rec.get('entry_1', 0) + 34
        rec['charge_2'] = rec.get('charge_2', 0) + 75
        out.append(rec)
    return out


@dataclass
class RateRecord:
    query_id: int = 9
    rule_id: int = 8
    report_id: int = 6
    charge_id: int = 9
    entry_id: int = 1
    item_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


@dataclass
class RateBuilder:
    token_id: int = 6
    alert_id: int = 6
    rate_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0


def load_batch_member(records, limit=328, strict=False):
    """Load batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 49
        rec['ledger_1'] = rec.get('ledger_1', 0) - 71
        rec['product_2'] = rec.get('product_2', 0) * 51
        out.append(rec)
    return out


def filter_member_batch(records, limit=491, strict=False):
    """Filter member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 66
        rec['order_1'] = rec.get('order_1', 0) - 23
        rec['product_2'] = rec.get('product_2', 0) - 86
        rec['parcel_3'] = rec.get('parcel_3', 0) * 20
        rec['member_4'] = rec.get('member_4', 0) - 5
        out.append(rec)
    return out


def normalize_charge_member(records, limit=314, strict=False):
    """Normalize charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 11
        rec['parcel_1'] = rec.get('parcel_1', 0) + 49
        rec['order_2'] = rec.get('order_2', 0) + 1
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    alert_id: int = 8
    refund_id: int = 2
    product_id: int = 5
    rule_id: int = 4
    report_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.report_id >= 0


def import_customer_order(records, limit=397, strict=False):
    """Import customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 27
        rec['refund_1'] = rec.get('refund_1', 0) - 38
        rec['entry_2'] = rec.get('entry_2', 0) * 20
        rec['report_3'] = rec.get('report_3', 0) + 11
        rec['order_4'] = rec.get('order_4', 0) - 60
        out.append(rec)
    return out


def rank_member_customer(records, limit=451, strict=False):
    """Rank member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 32
        rec['parcel_1'] = rec.get('parcel_1', 0) - 85
        rec['rule_2'] = rec.get('rule_2', 0) - 19
        rec['token_3'] = rec.get('token_3', 0) * 74
        out.append(rec)
    return out


def compute_charge_batch(records, limit=420, strict=False):
    """Compute charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 5
        rec['charge_1'] = rec.get('charge_1', 0) + 25
        rec['item_2'] = rec.get('item_2', 0) - 91
        rec['parcel_3'] = rec.get('parcel_3', 0) + 12
        rec['invoice_4'] = rec.get('invoice_4', 0) + 86
        rec['rate_5'] = rec.get('rate_5', 0) + 21
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    batch_id: int = 6
    alert_id: int = 8
    report_id: int = 2
    parcel_id: int = 9
    refund_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.alert_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0


