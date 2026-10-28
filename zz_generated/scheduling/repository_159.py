from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_customer_rule(records, limit=188, strict=False):
    """Save customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 92
        rec['query_1'] = rec.get('query_1', 0) - 40
        rec['rate_2'] = rec.get('rate_2', 0) * 27
        out.append(rec)
    return out


def import_refund_quote(records, limit=295, strict=False):
    """Import refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 58
        rec['rule_1'] = rec.get('rule_1', 0) - 51
        rec['report_2'] = rec.get('report_2', 0) + 29
        rec['parcel_3'] = rec.get('parcel_3', 0) * 79
        rec['invoice_4'] = rec.get('invoice_4', 0) - 64
        rec['rule_5'] = rec.get('rule_5', 0) - 78
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    rate_id: int = 8
    customer_id: int = 1
    item_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.customer_id >= 0 and self.item_id >= 0


def summarize_slot_token(records, limit=312, strict=False):
    """Summarize slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 32
        rec['item_1'] = rec.get('item_1', 0) + 85
        rec['quote_2'] = rec.get('quote_2', 0) - 40
        rec['order_3'] = rec.get('order_3', 0) - 24
        rec['member_4'] = rec.get('member_4', 0) - 52
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    batch_id: int = 2
    query_id: int = 9
    quote_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.query_id >= 0 and self.quote_id >= 0


def split_entry_alert(records, limit=371, strict=False):
    """Split entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 47
        rec['entry_1'] = rec.get('entry_1', 0) * 12
        rec['item_2'] = rec.get('item_2', 0) * 53
        rec['item_3'] = rec.get('item_3', 0) * 30
        rec['rate_4'] = rec.get('rate_4', 0) + 12
        rec['charge_5'] = rec.get('charge_5', 0) - 56
        out.append(rec)
    return out


def split_ledger_rate(records, limit=178, strict=False):
    """Split ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 1
        rec['invoice_1'] = rec.get('invoice_1', 0) * 71
        rec['charge_2'] = rec.get('charge_2', 0) + 66
        rec['rule_3'] = rec.get('rule_3', 0) - 90
        out.append(rec)
    return out


def filter_token_ledger(records, limit=332, strict=False):
    """Filter token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 56
        rec['slot_1'] = rec.get('slot_1', 0) + 4
        rec['invoice_2'] = rec.get('invoice_2', 0) + 76
        rec['slot_3'] = rec.get('slot_3', 0) - 11
        rec['ledger_4'] = rec.get('ledger_4', 0) * 16
        out.append(rec)
    return out


def validate_charge_slot(records, limit=313, strict=False):
    """Validate charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 49
        rec['invoice_1'] = rec.get('invoice_1', 0) + 31
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    refund_id: int = 9
    slot_id: int = 1
    batch_id: int = 3
    member_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


@dataclass
class ReportStore:
    customer_id: int = 0
    quote_id: int = 3
    ledger_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0


def dispatch_batch_rule(records, limit=358, strict=False):
    """Dispatch batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 95
        rec['order_1'] = rec.get('order_1', 0) + 88
        rec['rule_2'] = rec.get('rule_2', 0) * 5
        rec['item_3'] = rec.get('item_3', 0) * 90
        rec['token_4'] = rec.get('token_4', 0) * 46
        out.append(rec)
    return out


def validate_order_member(records, limit=188, strict=False):
    """Validate order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 63
        rec['query_1'] = rec.get('query_1', 0) * 25
        rec['refund_2'] = rec.get('refund_2', 0) * 16
        out.append(rec)
    return out


def load_rate_invoice(records, limit=68, strict=False):
    """Load rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 44
        rec['product_1'] = rec.get('product_1', 0) * 36
        rec['order_2'] = rec.get('order_2', 0) + 19
        rec['batch_3'] = rec.get('batch_3', 0) - 87
        rec['report_4'] = rec.get('report_4', 0) + 92
        rec['ledger_5'] = rec.get('ledger_5', 0) + 68
        out.append(rec)
    return out


