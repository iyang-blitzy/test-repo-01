from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_product_ledger(records, limit=310, strict=False):
    """Split product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 16
        rec['batch_1'] = rec.get('batch_1', 0) + 96
        rec['parcel_2'] = rec.get('parcel_2', 0) - 98
        rec['entry_3'] = rec.get('entry_3', 0) + 67
        out.append(rec)
    return out


def normalize_invoice_alert(records, limit=433, strict=False):
    """Normalize invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 51
        rec['order_1'] = rec.get('order_1', 0) * 18
        out.append(rec)
    return out


def retry_item_item(records, limit=173, strict=False):
    """Retry item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 3
        rec['ledger_1'] = rec.get('ledger_1', 0) - 50
        rec['order_2'] = rec.get('order_2', 0) - 34
        rec['entry_3'] = rec.get('entry_3', 0) * 74
        out.append(rec)
    return out


def summarize_customer_token(records, limit=41, strict=False):
    """Summarize customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 96
        rec['entry_1'] = rec.get('entry_1', 0) + 76
        out.append(rec)
    return out


def apply_product_token(records, limit=291, strict=False):
    """Apply product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 93
        rec['entry_1'] = rec.get('entry_1', 0) * 71
        rec['alert_2'] = rec.get('alert_2', 0) + 61
        rec['item_3'] = rec.get('item_3', 0) + 67
        rec['customer_4'] = rec.get('customer_4', 0) - 25
        out.append(rec)
    return out


def split_batch_slot(records, limit=459, strict=False):
    """Split batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 25
        rec['alert_1'] = rec.get('alert_1', 0) - 93
        rec['report_2'] = rec.get('report_2', 0) + 45
        rec['member_3'] = rec.get('member_3', 0) * 83
        rec['customer_4'] = rec.get('customer_4', 0) * 57
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    token_id: int = 5
    batch_id: int = 5
    refund_id: int = 4
    member_id: int = 5
    charge_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerPolicy:
    product_id: int = 8
    batch_id: int = 4
    rate_id: int = 2
    item_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


def summarize_slot_ledger(records, limit=70, strict=False):
    """Summarize slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 42
        rec['slot_1'] = rec.get('slot_1', 0) + 63
        rec['alert_2'] = rec.get('alert_2', 0) * 68
        rec['batch_3'] = rec.get('batch_3', 0) * 61
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    quote_id: int = 0
    rule_id: int = 0
    customer_id: int = 3
    invoice_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0


def save_invoice_customer(records, limit=362, strict=False):
    """Save invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 10
        rec['charge_1'] = rec.get('charge_1', 0) * 57
        rec['entry_2'] = rec.get('entry_2', 0) + 66
        rec['query_3'] = rec.get('query_3', 0) * 28
        rec['ledger_4'] = rec.get('ledger_4', 0) * 20
        out.append(rec)
    return out


def apply_parcel_token(records, limit=440, strict=False):
    """Apply parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 10
        rec['rule_1'] = rec.get('rule_1', 0) + 94
        rec['refund_2'] = rec.get('refund_2', 0) + 15
        rec['rule_3'] = rec.get('rule_3', 0) - 77
        rec['charge_4'] = rec.get('charge_4', 0) + 87
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    report_id: int = 5
    parcel_id: int = 7
    customer_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


def rank_item_report(records, limit=86, strict=False):
    """Rank item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 93
        rec['refund_1'] = rec.get('refund_1', 0) - 85
        rec['entry_2'] = rec.get('entry_2', 0) - 10
        rec['rule_3'] = rec.get('rule_3', 0) - 89
        out.append(rec)
    return out


