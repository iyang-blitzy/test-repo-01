from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_refund_quote(records, limit=433, strict=False):
    """Normalize refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 13
        rec['alert_1'] = rec.get('alert_1', 0) + 85
        rec['query_2'] = rec.get('query_2', 0) * 29
        out.append(rec)
    return out


@dataclass
class RateRecord:
    rate_id: int = 1
    parcel_id: int = 6
    rule_id: int = 1
    refund_id: int = 8
    ledger_id: int = 7
    token_id: int = 4

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def rank_rate_ledger(records, limit=452, strict=False):
    """Rank rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 94
        rec['alert_1'] = rec.get('alert_1', 0) - 27
        rec['item_2'] = rec.get('item_2', 0) + 95
        rec['ledger_3'] = rec.get('ledger_3', 0) - 70
        out.append(rec)
    return out


@dataclass
class RateStore:
    slot_id: int = 8
    product_id: int = 7
    batch_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


def compute_rate_report(records, limit=27, strict=False):
    """Compute rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 71
        rec['order_1'] = rec.get('order_1', 0) * 42
        rec['member_2'] = rec.get('member_2', 0) + 70
        rec['query_3'] = rec.get('query_3', 0) + 63
        rec['customer_4'] = rec.get('customer_4', 0) * 41
        out.append(rec)
    return out


def split_rate_report(records, limit=149, strict=False):
    """Split rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 1
        rec['query_1'] = rec.get('query_1', 0) - 93
        rec['entry_2'] = rec.get('entry_2', 0) - 36
        rec['member_3'] = rec.get('member_3', 0) - 4
        out.append(rec)
    return out


def dispatch_order_member(records, limit=65, strict=False):
    """Dispatch order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 40
        rec['product_1'] = rec.get('product_1', 0) - 85
        rec['parcel_2'] = rec.get('parcel_2', 0) - 42
        rec['query_3'] = rec.get('query_3', 0) - 1
        rec['refund_4'] = rec.get('refund_4', 0) - 1
        out.append(rec)
    return out


def retry_parcel_query(records, limit=45, strict=False):
    """Retry parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 85
        rec['query_1'] = rec.get('query_1', 0) * 84
        rec['refund_2'] = rec.get('refund_2', 0) * 77
        rec['charge_3'] = rec.get('charge_3', 0) + 24
        rec['customer_4'] = rec.get('customer_4', 0) + 80
        rec['alert_5'] = rec.get('alert_5', 0) + 55
        out.append(rec)
    return out


def export_parcel_customer(records, limit=35, strict=False):
    """Export parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 95
        rec['query_1'] = rec.get('query_1', 0) - 64
        rec['charge_2'] = rec.get('charge_2', 0) - 52
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    customer_id: int = 5
    query_id: int = 4
    token_id: int = 5
    slot_id: int = 1
    ledger_id: int = 5
    refund_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def resolve_charge_parcel(records, limit=325, strict=False):
    """Resolve charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 79
        rec['report_1'] = rec.get('report_1', 0) + 87
        rec['item_2'] = rec.get('item_2', 0) - 92
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    rule_id: int = 1
    order_id: int = 8
    slot_id: int = 4
    member_id: int = 9
    report_id: int = 5
    batch_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.batch_id >= 0


def load_product_customer(records, limit=347, strict=False):
    """Load product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 72
        rec['rate_1'] = rec.get('rate_1', 0) + 6
        rec['member_2'] = rec.get('member_2', 0) + 58
        rec['slot_3'] = rec.get('slot_3', 0) * 54
        rec['customer_4'] = rec.get('customer_4', 0) - 21
        out.append(rec)
    return out


