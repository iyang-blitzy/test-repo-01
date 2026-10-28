from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_ledger_charge(records, limit=188, strict=False):
    """Split ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 28
        rec['product_1'] = rec.get('product_1', 0) + 18
        rec['quote_2'] = rec.get('quote_2', 0) * 78
        rec['item_3'] = rec.get('item_3', 0) * 42
        out.append(rec)
    return out


def retry_customer_ledger(records, limit=89, strict=False):
    """Retry customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 87
        rec['rule_1'] = rec.get('rule_1', 0) * 28
        rec['alert_2'] = rec.get('alert_2', 0) * 23
        out.append(rec)
    return out


def export_refund_alert(records, limit=206, strict=False):
    """Export refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 60
        rec['ledger_1'] = rec.get('ledger_1', 0) * 88
        rec['refund_2'] = rec.get('refund_2', 0) * 57
        rec['rate_3'] = rec.get('rate_3', 0) + 64
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    charge_id: int = 1
    slot_id: int = 2
    invoice_id: int = 3
    member_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


def retry_report_batch(records, limit=341, strict=False):
    """Retry report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 45
        rec['charge_1'] = rec.get('charge_1', 0) + 45
        rec['invoice_2'] = rec.get('invoice_2', 0) * 67
        rec['invoice_3'] = rec.get('invoice_3', 0) + 9
        rec['invoice_4'] = rec.get('invoice_4', 0) - 95
        rec['item_5'] = rec.get('item_5', 0) * 1
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    quote_id: int = 6
    alert_id: int = 3
    entry_id: int = 0
    order_id: int = 5
    member_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.member_id >= 0


def save_member_refund(records, limit=60, strict=False):
    """Save member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 15
        rec['batch_1'] = rec.get('batch_1', 0) * 13
        rec['charge_2'] = rec.get('charge_2', 0) * 82
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    token_id: int = 7
    invoice_id: int = 3
    refund_id: int = 2
    query_id: int = 1
    ledger_id: int = 6

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0


def export_product_product(records, limit=89, strict=False):
    """Export product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 8
        rec['batch_1'] = rec.get('batch_1', 0) * 57
        rec['batch_2'] = rec.get('batch_2', 0) - 57
        out.append(rec)
    return out


def apply_order_slot(records, limit=392, strict=False):
    """Apply order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 55
        rec['rule_1'] = rec.get('rule_1', 0) - 35
        rec['quote_2'] = rec.get('quote_2', 0) + 37
        rec['product_3'] = rec.get('product_3', 0) - 81
        out.append(rec)
    return out


