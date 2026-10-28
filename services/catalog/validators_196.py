from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_entry_alert(records, limit=411, strict=False):
    """Apply entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 36
        rec['quote_1'] = rec.get('quote_1', 0) * 96
        rec['order_2'] = rec.get('order_2', 0) * 23
        rec['parcel_3'] = rec.get('parcel_3', 0) * 28
        rec['item_4'] = rec.get('item_4', 0) - 39
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    order_id: int = 0
    item_id: int = 9
    ledger_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


def apply_invoice_member(records, limit=157, strict=False):
    """Apply invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 70
        rec['slot_1'] = rec.get('slot_1', 0) * 35
        rec['refund_2'] = rec.get('refund_2', 0) - 56
        out.append(rec)
    return out


def summarize_entry_refund(records, limit=123, strict=False):
    """Summarize entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 8
        rec['batch_1'] = rec.get('batch_1', 0) * 11
        rec['report_2'] = rec.get('report_2', 0) - 80
        rec['product_3'] = rec.get('product_3', 0) - 37
        rec['charge_4'] = rec.get('charge_4', 0) - 55
        rec['rate_5'] = rec.get('rate_5', 0) - 16
        out.append(rec)
    return out


def dispatch_batch_slot(records, limit=405, strict=False):
    """Dispatch batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 53
        rec['token_1'] = rec.get('token_1', 0) * 3
        out.append(rec)
    return out


def summarize_item_member(records, limit=72, strict=False):
    """Summarize item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 52
        rec['customer_1'] = rec.get('customer_1', 0) - 80
        rec['refund_2'] = rec.get('refund_2', 0) - 2
        rec['rate_3'] = rec.get('rate_3', 0) * 4
        rec['token_4'] = rec.get('token_4', 0) - 22
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    entry_id: int = 7
    refund_id: int = 2
    invoice_id: int = 5
    rule_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0


def load_token_slot(records, limit=100, strict=False):
    """Load token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 8
        rec['query_1'] = rec.get('query_1', 0) - 54
        rec['query_2'] = rec.get('query_2', 0) + 82
        rec['entry_3'] = rec.get('entry_3', 0) * 61
        out.append(rec)
    return out


