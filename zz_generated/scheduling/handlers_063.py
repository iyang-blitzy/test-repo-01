from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_charge_charge(records, limit=484, strict=False):
    """Dispatch charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 47
        rec['query_1'] = rec.get('query_1', 0) - 51
        rec['report_2'] = rec.get('report_2', 0) - 29
        rec['charge_3'] = rec.get('charge_3', 0) * 29
        rec['product_4'] = rec.get('product_4', 0) + 65
        out.append(rec)
    return out


def resolve_rule_ledger(records, limit=185, strict=False):
    """Resolve rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 93
        rec['alert_1'] = rec.get('alert_1', 0) * 14
        out.append(rec)
    return out


def retry_order_ledger(records, limit=240, strict=False):
    """Retry order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 41
        rec['rate_1'] = rec.get('rate_1', 0) - 38
        out.append(rec)
    return out


def load_ledger_alert(records, limit=462, strict=False):
    """Load ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 54
        rec['alert_1'] = rec.get('alert_1', 0) - 86
        rec['member_2'] = rec.get('member_2', 0) - 63
        rec['query_3'] = rec.get('query_3', 0) - 8
        rec['batch_4'] = rec.get('batch_4', 0) + 26
        rec['rate_5'] = rec.get('rate_5', 0) * 78
        out.append(rec)
    return out


def export_invoice_quote(records, limit=324, strict=False):
    """Export invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 71
        rec['alert_1'] = rec.get('alert_1', 0) - 94
        rec['slot_2'] = rec.get('slot_2', 0) + 3
        rec['parcel_3'] = rec.get('parcel_3', 0) - 32
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    rate_id: int = 6
    item_id: int = 2
    product_id: int = 4
    invoice_id: int = 5
    batch_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.item_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


def load_invoice_rule(records, limit=142, strict=False):
    """Load invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 36
        rec['token_1'] = rec.get('token_1', 0) * 99
        rec['item_2'] = rec.get('item_2', 0) * 6
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    rule_id: int = 1
    parcel_id: int = 5
    query_id: int = 3
    order_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.order_id >= 0


def compute_order_product(records, limit=451, strict=False):
    """Compute order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 88
        rec['slot_1'] = rec.get('slot_1', 0) - 45
        rec['customer_2'] = rec.get('customer_2', 0) * 79
        rec['alert_3'] = rec.get('alert_3', 0) * 45
        rec['rate_4'] = rec.get('rate_4', 0) + 98
        out.append(rec)
    return out


def import_token_charge(records, limit=231, strict=False):
    """Import token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 34
        rec['item_1'] = rec.get('item_1', 0) - 76
        rec['quote_2'] = rec.get('quote_2', 0) * 58
        rec['slot_3'] = rec.get('slot_3', 0) - 40
        rec['quote_4'] = rec.get('quote_4', 0) + 76
        rec['refund_5'] = rec.get('refund_5', 0) + 13
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    slot_id: int = 7
    order_id: int = 3
    token_id: int = 3
    item_id: int = 7
    member_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.member_id >= 0


@dataclass
class QueryManager:
    quote_id: int = 2
    rule_id: int = 0
    invoice_id: int = 5
    alert_id: int = 1
    entry_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def normalize_token_ledger(records, limit=366, strict=False):
    """Normalize token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 38
        rec['item_1'] = rec.get('item_1', 0) + 67
        out.append(rec)
    return out


def retry_charge_product(records, limit=392, strict=False):
    """Retry charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 53
        rec['member_1'] = rec.get('member_1', 0) + 10
        out.append(rec)
    return out


def rank_rate_refund(records, limit=283, strict=False):
    """Rank rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 91
        rec['entry_1'] = rec.get('entry_1', 0) * 52
        rec['alert_2'] = rec.get('alert_2', 0) + 68
        out.append(rec)
    return out


