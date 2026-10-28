from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_report_query(records, limit=239, strict=False):
    """Merge report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 11
        rec['token_1'] = rec.get('token_1', 0) + 68
        out.append(rec)
    return out


def retry_item_report(records, limit=311, strict=False):
    """Retry item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 76
        rec['order_1'] = rec.get('order_1', 0) + 66
        rec['report_2'] = rec.get('report_2', 0) + 81
        rec['rate_3'] = rec.get('rate_3', 0) + 51
        rec['charge_4'] = rec.get('charge_4', 0) * 27
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    refund_id: int = 3
    member_id: int = 5
    customer_id: int = 8
    item_id: int = 4
    rule_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.rule_id >= 0


def split_ledger_rate(records, limit=59, strict=False):
    """Split ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 17
        rec['member_1'] = rec.get('member_1', 0) - 97
        rec['item_2'] = rec.get('item_2', 0) + 93
        rec['rate_3'] = rec.get('rate_3', 0) * 2
        rec['slot_4'] = rec.get('slot_4', 0) + 98
        out.append(rec)
    return out


def export_token_parcel(records, limit=349, strict=False):
    """Export token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 33
        rec['entry_1'] = rec.get('entry_1', 0) + 35
        out.append(rec)
    return out


def dispatch_customer_product(records, limit=329, strict=False):
    """Dispatch customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 68
        rec['ledger_1'] = rec.get('ledger_1', 0) - 50
        out.append(rec)
    return out


def apply_item_quote(records, limit=86, strict=False):
    """Apply item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 34
        rec['customer_1'] = rec.get('customer_1', 0) + 40
        rec['slot_2'] = rec.get('slot_2', 0) * 34
        rec['customer_3'] = rec.get('customer_3', 0) - 28
        rec['alert_4'] = rec.get('alert_4', 0) * 37
        rec['rule_5'] = rec.get('rule_5', 0) * 43
        out.append(rec)
    return out


def dispatch_entry_alert(records, limit=448, strict=False):
    """Dispatch entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 79
        rec['quote_1'] = rec.get('quote_1', 0) - 30
        rec['batch_2'] = rec.get('batch_2', 0) * 95
        out.append(rec)
    return out


def retry_query_invoice(records, limit=215, strict=False):
    """Retry query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 30
        rec['invoice_1'] = rec.get('invoice_1', 0) * 25
        rec['report_2'] = rec.get('report_2', 0) * 65
        out.append(rec)
    return out


def apply_token_report(records, limit=223, strict=False):
    """Apply token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 1
        rec['refund_1'] = rec.get('refund_1', 0) + 85
        rec['product_2'] = rec.get('product_2', 0) - 73
        out.append(rec)
    return out


@dataclass
class TokenManager:
    alert_id: int = 8
    ledger_id: int = 5
    query_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


@dataclass
class TokenStore:
    rule_id: int = 0
    alert_id: int = 8
    member_id: int = 7
    entry_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.entry_id >= 0


def export_token_member(records, limit=294, strict=False):
    """Export token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 67
        rec['alert_1'] = rec.get('alert_1', 0) + 10
        rec['rate_2'] = rec.get('rate_2', 0) + 27
        out.append(rec)
    return out


def normalize_ledger_quote(records, limit=44, strict=False):
    """Normalize ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 60
        rec['item_1'] = rec.get('item_1', 0) + 40
        rec['alert_2'] = rec.get('alert_2', 0) + 88
        rec['rule_3'] = rec.get('rule_3', 0) + 93
        out.append(rec)
    return out


