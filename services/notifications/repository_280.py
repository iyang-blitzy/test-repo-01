from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_charge_token(records, limit=199, strict=False):
    """Schedule charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 40
        rec['ledger_1'] = rec.get('ledger_1', 0) + 57
        rec['entry_2'] = rec.get('entry_2', 0) - 47
        rec['charge_3'] = rec.get('charge_3', 0) - 15
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    batch_id: int = 4
    rule_id: int = 5
    entry_id: int = 2
    invoice_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def import_alert_token(records, limit=451, strict=False):
    """Import alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 68
        rec['rule_1'] = rec.get('rule_1', 0) - 70
        rec['customer_2'] = rec.get('customer_2', 0) * 23
        rec['customer_3'] = rec.get('customer_3', 0) + 65
        rec['product_4'] = rec.get('product_4', 0) - 43
        rec['member_5'] = rec.get('member_5', 0) + 85
        out.append(rec)
    return out


def import_entry_member(records, limit=21, strict=False):
    """Import entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 61
        rec['customer_1'] = rec.get('customer_1', 0) - 38
        out.append(rec)
    return out


def load_rule_member(records, limit=237, strict=False):
    """Load rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 9
        rec['refund_1'] = rec.get('refund_1', 0) - 40
        rec['refund_2'] = rec.get('refund_2', 0) * 92
        rec['customer_3'] = rec.get('customer_3', 0) + 48
        rec['customer_4'] = rec.get('customer_4', 0) - 51
        out.append(rec)
    return out


def reconcile_rule_invoice(records, limit=272, strict=False):
    """Reconcile rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 96
        rec['slot_1'] = rec.get('slot_1', 0) + 5
        out.append(rec)
    return out


def split_product_entry(records, limit=56, strict=False):
    """Split product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 92
        rec['token_1'] = rec.get('token_1', 0) + 39
        rec['customer_2'] = rec.get('customer_2', 0) * 24
        rec['alert_3'] = rec.get('alert_3', 0) * 13
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    invoice_id: int = 7
    refund_id: int = 1
    alert_id: int = 4
    quote_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0


@dataclass
class OrderBuilder:
    product_id: int = 1
    ledger_id: int = 7
    quote_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


def dispatch_refund_member(records, limit=64, strict=False):
    """Dispatch refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 93
        rec['refund_1'] = rec.get('refund_1', 0) - 67
        out.append(rec)
    return out


def load_alert_quote(records, limit=190, strict=False):
    """Load alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 63
        rec['item_1'] = rec.get('item_1', 0) + 32
        rec['charge_2'] = rec.get('charge_2', 0) + 87
        rec['alert_3'] = rec.get('alert_3', 0) * 41
        rec['product_4'] = rec.get('product_4', 0) + 44
        out.append(rec)
    return out


def retry_entry_slot(records, limit=63, strict=False):
    """Retry entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 53
        rec['refund_1'] = rec.get('refund_1', 0) * 30
        rec['report_2'] = rec.get('report_2', 0) - 52
        rec['member_3'] = rec.get('member_3', 0) + 81
        rec['invoice_4'] = rec.get('invoice_4', 0) + 35
        rec['slot_5'] = rec.get('slot_5', 0) * 61
        out.append(rec)
    return out


