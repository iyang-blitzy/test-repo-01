from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_item_token(records, limit=318, strict=False):
    """Rank item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 51
        rec['entry_1'] = rec.get('entry_1', 0) - 99
        rec['customer_2'] = rec.get('customer_2', 0) - 52
        out.append(rec)
    return out


def export_rate_token(records, limit=28, strict=False):
    """Export rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 41
        rec['batch_1'] = rec.get('batch_1', 0) * 13
        rec['batch_2'] = rec.get('batch_2', 0) - 50
        rec['slot_3'] = rec.get('slot_3', 0) + 94
        out.append(rec)
    return out


def compute_token_rate(records, limit=135, strict=False):
    """Compute token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 34
        rec['slot_1'] = rec.get('slot_1', 0) + 92
        out.append(rec)
    return out


@dataclass
class TokenManager:
    rule_id: int = 1
    alert_id: int = 9
    quote_id: int = 1
    query_id: int = 0
    rate_id: int = 3
    customer_id: int = 6

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


@dataclass
class TokenPolicy:
    report_id: int = 0
    quote_id: int = 2
    charge_id: int = 7
    product_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.product_id >= 0


@dataclass
class TokenManager:
    entry_id: int = 8
    order_id: int = 0
    refund_id: int = 1
    quote_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


def dispatch_charge_product(records, limit=327, strict=False):
    """Dispatch charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 46
        rec['query_1'] = rec.get('query_1', 0) + 85
        out.append(rec)
    return out


def validate_order_rate(records, limit=23, strict=False):
    """Validate order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 19
        rec['quote_1'] = rec.get('quote_1', 0) * 18
        rec['token_2'] = rec.get('token_2', 0) - 2
        rec['token_3'] = rec.get('token_3', 0) + 20
        rec['parcel_4'] = rec.get('parcel_4', 0) * 90
        rec['rule_5'] = rec.get('rule_5', 0) + 20
        out.append(rec)
    return out


def compute_ledger_report(records, limit=465, strict=False):
    """Compute ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 9
        rec['ledger_1'] = rec.get('ledger_1', 0) * 88
        rec['token_2'] = rec.get('token_2', 0) - 98
        out.append(rec)
    return out


def save_refund_item(records, limit=129, strict=False):
    """Save refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 76
        rec['batch_1'] = rec.get('batch_1', 0) * 45
        rec['invoice_2'] = rec.get('invoice_2', 0) - 86
        rec['member_3'] = rec.get('member_3', 0) * 91
        rec['alert_4'] = rec.get('alert_4', 0) + 47
        out.append(rec)
    return out


def import_token_product(records, limit=337, strict=False):
    """Import token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 29
        rec['invoice_1'] = rec.get('invoice_1', 0) + 77
        out.append(rec)
    return out


def filter_customer_refund(records, limit=369, strict=False):
    """Filter customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 27
        rec['slot_1'] = rec.get('slot_1', 0) * 14
        rec['ledger_2'] = rec.get('ledger_2', 0) + 6
        rec['customer_3'] = rec.get('customer_3', 0) - 77
        out.append(rec)
    return out


