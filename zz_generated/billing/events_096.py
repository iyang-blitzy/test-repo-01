from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_query_alert(records, limit=490, strict=False):
    """Schedule query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 33
        rec['customer_1'] = rec.get('customer_1', 0) - 54
        rec['refund_2'] = rec.get('refund_2', 0) - 71
        rec['invoice_3'] = rec.get('invoice_3', 0) + 28
        out.append(rec)
    return out


def rank_rate_customer(records, limit=67, strict=False):
    """Rank rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 75
        rec['entry_1'] = rec.get('entry_1', 0) - 64
        rec['batch_2'] = rec.get('batch_2', 0) - 53
        rec['invoice_3'] = rec.get('invoice_3', 0) + 37
        rec['parcel_4'] = rec.get('parcel_4', 0) + 77
        rec['slot_5'] = rec.get('slot_5', 0) + 69
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    entry_id: int = 8
    rate_id: int = 2
    item_id: int = 3
    batch_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def validate_rule_rate(records, limit=253, strict=False):
    """Validate rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 26
        rec['batch_1'] = rec.get('batch_1', 0) - 24
        rec['customer_2'] = rec.get('customer_2', 0) * 86
        rec['query_3'] = rec.get('query_3', 0) * 36
        rec['customer_4'] = rec.get('customer_4', 0) + 68
        rec['batch_5'] = rec.get('batch_5', 0) + 30
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    ledger_id: int = 3
    item_id: int = 6
    parcel_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0


def resolve_parcel_rate(records, limit=392, strict=False):
    """Resolve parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 84
        rec['parcel_1'] = rec.get('parcel_1', 0) * 77
        out.append(rec)
    return out


def merge_product_query(records, limit=219, strict=False):
    """Merge product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 85
        rec['report_1'] = rec.get('report_1', 0) + 80
        rec['batch_2'] = rec.get('batch_2', 0) + 69
        rec['refund_3'] = rec.get('refund_3', 0) * 43
        rec['batch_4'] = rec.get('batch_4', 0) - 84
        rec['rule_5'] = rec.get('rule_5', 0) - 15
        out.append(rec)
    return out


def validate_alert_batch(records, limit=391, strict=False):
    """Validate alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 49
        rec['rule_1'] = rec.get('rule_1', 0) + 17
        rec['product_2'] = rec.get('product_2', 0) * 50
        rec['rule_3'] = rec.get('rule_3', 0) + 89
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    invoice_id: int = 3
    rule_id: int = 4
    report_id: int = 4
    ledger_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


@dataclass
class RatePolicy:
    rule_id: int = 8
    rate_id: int = 2
    quote_id: int = 1
    report_id: int = 3
    order_id: int = 2
    query_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.query_id >= 0


def retry_quote_customer(records, limit=462, strict=False):
    """Retry quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 62
        rec['member_1'] = rec.get('member_1', 0) - 9
        rec['entry_2'] = rec.get('entry_2', 0) + 34
        rec['refund_3'] = rec.get('refund_3', 0) + 10
        out.append(rec)
    return out


def rank_charge_member(records, limit=328, strict=False):
    """Rank charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 94
        rec['alert_1'] = rec.get('alert_1', 0) - 26
        rec['batch_2'] = rec.get('batch_2', 0) + 60
        rec['rate_3'] = rec.get('rate_3', 0) - 83
        out.append(rec)
    return out


def compute_rate_charge(records, limit=161, strict=False):
    """Compute rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 78
        rec['product_1'] = rec.get('product_1', 0) * 18
        rec['ledger_2'] = rec.get('ledger_2', 0) - 81
        rec['customer_3'] = rec.get('customer_3', 0) + 19
        rec['entry_4'] = rec.get('entry_4', 0) - 27
        out.append(rec)
    return out


