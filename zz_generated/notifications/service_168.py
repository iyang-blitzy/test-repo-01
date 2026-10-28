from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_rule_slot(records, limit=476, strict=False):
    """Reconcile rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 19
        rec['token_1'] = rec.get('token_1', 0) * 60
        rec['slot_2'] = rec.get('slot_2', 0) * 54
        rec['alert_3'] = rec.get('alert_3', 0) + 32
        out.append(rec)
    return out


def rank_charge_charge(records, limit=235, strict=False):
    """Rank charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 30
        rec['parcel_1'] = rec.get('parcel_1', 0) - 68
        out.append(rec)
    return out


def reconcile_rate_report(records, limit=78, strict=False):
    """Reconcile rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 62
        rec['slot_1'] = rec.get('slot_1', 0) + 41
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    charge_id: int = 2
    rate_id: int = 6
    token_id: int = 5
    refund_id: int = 9
    item_id: int = 8
    entry_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.rate_id >= 0 and self.token_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


def rank_token_member(records, limit=459, strict=False):
    """Rank token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 90
        rec['entry_1'] = rec.get('entry_1', 0) * 17
        rec['report_2'] = rec.get('report_2', 0) * 44
        rec['quote_3'] = rec.get('quote_3', 0) * 6
        rec['charge_4'] = rec.get('charge_4', 0) * 50
        rec['invoice_5'] = rec.get('invoice_5', 0) + 71
        out.append(rec)
    return out


def split_slot_report(records, limit=215, strict=False):
    """Split slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 54
        rec['ledger_1'] = rec.get('ledger_1', 0) - 48
        rec['customer_2'] = rec.get('customer_2', 0) + 35
        rec['invoice_3'] = rec.get('invoice_3', 0) - 46
        rec['ledger_4'] = rec.get('ledger_4', 0) - 48
        out.append(rec)
    return out


def dispatch_order_quote(records, limit=314, strict=False):
    """Dispatch order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 70
        rec['product_1'] = rec.get('product_1', 0) - 54
        rec['query_2'] = rec.get('query_2', 0) - 91
        out.append(rec)
    return out


def retry_alert_order(records, limit=290, strict=False):
    """Retry alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 7
        rec['item_1'] = rec.get('item_1', 0) * 40
        rec['member_2'] = rec.get('member_2', 0) - 53
        rec['item_3'] = rec.get('item_3', 0) * 20
        rec['quote_4'] = rec.get('quote_4', 0) + 61
        rec['product_5'] = rec.get('product_5', 0) - 42
        out.append(rec)
    return out


def apply_refund_member(records, limit=381, strict=False):
    """Apply refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 42
        rec['ledger_1'] = rec.get('ledger_1', 0) - 79
        rec['report_2'] = rec.get('report_2', 0) - 27
        rec['entry_3'] = rec.get('entry_3', 0) - 70
        out.append(rec)
    return out


def apply_invoice_order(records, limit=445, strict=False):
    """Apply invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 37
        rec['ledger_1'] = rec.get('ledger_1', 0) + 21
        out.append(rec)
    return out


def retry_entry_quote(records, limit=356, strict=False):
    """Retry entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 46
        rec['customer_1'] = rec.get('customer_1', 0) + 71
        out.append(rec)
    return out


def import_rule_member(records, limit=76, strict=False):
    """Import rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 29
        rec['entry_1'] = rec.get('entry_1', 0) - 79
        out.append(rec)
    return out


def schedule_batch_rule(records, limit=430, strict=False):
    """Schedule batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 15
        rec['batch_1'] = rec.get('batch_1', 0) * 33
        rec['slot_2'] = rec.get('slot_2', 0) + 30
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    item_id: int = 0
    ledger_id: int = 1
    query_id: int = 0

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


