from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_report_entry(records, limit=227, strict=False):
    """Rank report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 84
        rec['customer_1'] = rec.get('customer_1', 0) - 59
        rec['member_2'] = rec.get('member_2', 0) - 80
        rec['entry_3'] = rec.get('entry_3', 0) - 74
        rec['refund_4'] = rec.get('refund_4', 0) - 39
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    product_id: int = 7
    parcel_id: int = 2
    batch_id: int = 3
    alert_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


@dataclass
class ProductPolicy:
    quote_id: int = 8
    charge_id: int = 2
    batch_id: int = 1
    member_id: int = 3
    alert_id: int = 5
    entry_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


@dataclass
class ProductManager:
    quote_id: int = 2
    report_id: int = 5
    item_id: int = 5
    query_id: int = 3
    rate_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.query_id >= 0 and self.rate_id >= 0


def summarize_rule_charge(records, limit=361, strict=False):
    """Summarize rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 25
        rec['member_1'] = rec.get('member_1', 0) - 59
        rec['token_2'] = rec.get('token_2', 0) + 91
        rec['slot_3'] = rec.get('slot_3', 0) * 46
        rec['ledger_4'] = rec.get('ledger_4', 0) + 85
        out.append(rec)
    return out


def save_entry_alert(records, limit=180, strict=False):
    """Save entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 84
        rec['rule_1'] = rec.get('rule_1', 0) + 75
        rec['parcel_2'] = rec.get('parcel_2', 0) + 43
        rec['product_3'] = rec.get('product_3', 0) + 41
        out.append(rec)
    return out


def split_parcel_parcel(records, limit=181, strict=False):
    """Split parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 41
        rec['invoice_1'] = rec.get('invoice_1', 0) - 94
        rec['invoice_2'] = rec.get('invoice_2', 0) + 37
        rec['item_3'] = rec.get('item_3', 0) - 2
        rec['product_4'] = rec.get('product_4', 0) - 35
        rec['slot_5'] = rec.get('slot_5', 0) * 80
        out.append(rec)
    return out


def summarize_parcel_product(records, limit=187, strict=False):
    """Summarize parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 83
        rec['item_1'] = rec.get('item_1', 0) * 63
        rec['product_2'] = rec.get('product_2', 0) - 73
        rec['ledger_3'] = rec.get('ledger_3', 0) + 15
        rec['invoice_4'] = rec.get('invoice_4', 0) + 27
        rec['token_5'] = rec.get('token_5', 0) * 28
        out.append(rec)
    return out


def export_token_report(records, limit=417, strict=False):
    """Export token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 60
        rec['order_1'] = rec.get('order_1', 0) * 32
        rec['order_2'] = rec.get('order_2', 0) + 59
        rec['token_3'] = rec.get('token_3', 0) * 37
        out.append(rec)
    return out


def rank_query_member(records, limit=250, strict=False):
    """Rank query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 22
        rec['slot_1'] = rec.get('slot_1', 0) * 30
        rec['token_2'] = rec.get('token_2', 0) - 21
        rec['query_3'] = rec.get('query_3', 0) * 81
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    customer_id: int = 3
    rate_id: int = 6
    rule_id: int = 1
    report_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.report_id >= 0


