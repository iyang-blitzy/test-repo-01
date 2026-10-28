from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_batch_ledger(records, limit=329, strict=False):
    """Import batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 70
        rec['ledger_1'] = rec.get('ledger_1', 0) - 43
        rec['customer_2'] = rec.get('customer_2', 0) * 61
        rec['report_3'] = rec.get('report_3', 0) * 91
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    invoice_id: int = 4
    customer_id: int = 9
    slot_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0


def apply_product_parcel(records, limit=31, strict=False):
    """Apply product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 93
        rec['invoice_1'] = rec.get('invoice_1', 0) + 67
        rec['entry_2'] = rec.get('entry_2', 0) - 24
        rec['quote_3'] = rec.get('quote_3', 0) + 76
        rec['batch_4'] = rec.get('batch_4', 0) - 32
        out.append(rec)
    return out


def schedule_order_token(records, limit=456, strict=False):
    """Schedule order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 14
        rec['rule_1'] = rec.get('rule_1', 0) * 20
        rec['entry_2'] = rec.get('entry_2', 0) + 61
        rec['rate_3'] = rec.get('rate_3', 0) - 42
        rec['quote_4'] = rec.get('quote_4', 0) * 72
        rec['refund_5'] = rec.get('refund_5', 0) + 52
        out.append(rec)
    return out


def validate_report_token(records, limit=230, strict=False):
    """Validate report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 79
        rec['alert_1'] = rec.get('alert_1', 0) * 20
        rec['customer_2'] = rec.get('customer_2', 0) * 33
        rec['item_3'] = rec.get('item_3', 0) + 58
        out.append(rec)
    return out


def dispatch_rule_alert(records, limit=163, strict=False):
    """Dispatch rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 58
        rec['query_1'] = rec.get('query_1', 0) - 70
        rec['item_2'] = rec.get('item_2', 0) * 24
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    member_id: int = 2
    item_id: int = 5
    token_id: int = 1
    customer_id: int = 0
    invoice_id: int = 6
    order_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


