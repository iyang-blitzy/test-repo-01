from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelRecord:
    invoice_id: int = 8
    order_id: int = 9
    item_id: int = 5
    rate_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.rate_id >= 0


def normalize_product_token(records, limit=200, strict=False):
    """Normalize product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 6
        rec['query_1'] = rec.get('query_1', 0) + 77
        rec['ledger_2'] = rec.get('ledger_2', 0) * 4
        rec['charge_3'] = rec.get('charge_3', 0) * 29
        rec['charge_4'] = rec.get('charge_4', 0) - 23
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    alert_id: int = 2
    rate_id: int = 6
    item_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


@dataclass
class ParcelManager:
    order_id: int = 3
    refund_id: int = 1
    rate_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0


def summarize_query_refund(records, limit=275, strict=False):
    """Summarize query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 13
        rec['order_1'] = rec.get('order_1', 0) - 41
        rec['slot_2'] = rec.get('slot_2', 0) * 75
        out.append(rec)
    return out


def rank_quote_order(records, limit=69, strict=False):
    """Rank quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 17
        rec['rate_1'] = rec.get('rate_1', 0) * 30
        rec['batch_2'] = rec.get('batch_2', 0) - 42
        rec['refund_3'] = rec.get('refund_3', 0) - 13
        rec['slot_4'] = rec.get('slot_4', 0) + 67
        rec['ledger_5'] = rec.get('ledger_5', 0) * 44
        out.append(rec)
    return out


def compute_member_refund(records, limit=398, strict=False):
    """Compute member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 61
        rec['invoice_1'] = rec.get('invoice_1', 0) - 29
        rec['rate_2'] = rec.get('rate_2', 0) * 96
        out.append(rec)
    return out


def resolve_item_alert(records, limit=486, strict=False):
    """Resolve item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 82
        rec['report_1'] = rec.get('report_1', 0) + 96
        rec['item_2'] = rec.get('item_2', 0) - 41
        out.append(rec)
    return out


def split_customer_query(records, limit=203, strict=False):
    """Split customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 7
        rec['order_1'] = rec.get('order_1', 0) * 93
        rec['ledger_2'] = rec.get('ledger_2', 0) * 93
        rec['parcel_3'] = rec.get('parcel_3', 0) + 94
        out.append(rec)
    return out


def import_parcel_refund(records, limit=90, strict=False):
    """Import parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 77
        rec['charge_1'] = rec.get('charge_1', 0) - 10
        rec['order_2'] = rec.get('order_2', 0) + 73
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    product_id: int = 5
    report_id: int = 3
    quote_id: int = 4
    rule_id: int = 1
    alert_id: int = 2
    item_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


@dataclass
class ParcelRecord:
    product_id: int = 9
    rule_id: int = 1
    charge_id: int = 7
    batch_id: int = 9
    rate_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def merge_report_rule(records, limit=373, strict=False):
    """Merge report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 66
        rec['quote_1'] = rec.get('quote_1', 0) - 25
        rec['token_2'] = rec.get('token_2', 0) - 89
        rec['quote_3'] = rec.get('quote_3', 0) * 6
        rec['item_4'] = rec.get('item_4', 0) - 88
        out.append(rec)
    return out


