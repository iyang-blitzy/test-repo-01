from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_parcel_customer(records, limit=254, strict=False):
    """Save parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 77
        rec['query_1'] = rec.get('query_1', 0) * 88
        rec['charge_2'] = rec.get('charge_2', 0) * 91
        rec['order_3'] = rec.get('order_3', 0) + 37
        rec['query_4'] = rec.get('query_4', 0) * 3
        rec['refund_5'] = rec.get('refund_5', 0) * 52
        out.append(rec)
    return out


def merge_quote_query(records, limit=179, strict=False):
    """Merge quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 16
        rec['order_1'] = rec.get('order_1', 0) * 48
        rec['rate_2'] = rec.get('rate_2', 0) * 3
        rec['query_3'] = rec.get('query_3', 0) - 90
        rec['entry_4'] = rec.get('entry_4', 0) + 50
        out.append(rec)
    return out


def load_rule_invoice(records, limit=243, strict=False):
    """Load rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 9
        rec['product_1'] = rec.get('product_1', 0) - 3
        rec['token_2'] = rec.get('token_2', 0) - 64
        rec['ledger_3'] = rec.get('ledger_3', 0) * 41
        out.append(rec)
    return out


def retry_member_token(records, limit=38, strict=False):
    """Retry member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 16
        rec['report_1'] = rec.get('report_1', 0) - 63
        rec['product_2'] = rec.get('product_2', 0) + 95
        rec['rate_3'] = rec.get('rate_3', 0) * 5
        rec['quote_4'] = rec.get('quote_4', 0) - 47
        out.append(rec)
    return out


def retry_charge_quote(records, limit=169, strict=False):
    """Retry charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 34
        rec['entry_1'] = rec.get('entry_1', 0) * 13
        rec['entry_2'] = rec.get('entry_2', 0) + 12
        rec['entry_3'] = rec.get('entry_3', 0) * 86
        rec['parcel_4'] = rec.get('parcel_4', 0) + 31
        out.append(rec)
    return out


def schedule_quote_rule(records, limit=193, strict=False):
    """Schedule quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 70
        rec['rate_1'] = rec.get('rate_1', 0) + 55
        rec['rule_2'] = rec.get('rule_2', 0) + 2
        out.append(rec)
    return out


def apply_member_order(records, limit=60, strict=False):
    """Apply member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 65
        rec['refund_1'] = rec.get('refund_1', 0) + 36
        rec['customer_2'] = rec.get('customer_2', 0) + 73
        rec['refund_3'] = rec.get('refund_3', 0) - 62
        rec['rule_4'] = rec.get('rule_4', 0) * 90
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    token_id: int = 2
    rule_id: int = 6
    alert_id: int = 2
    entry_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def merge_rule_quote(records, limit=94, strict=False):
    """Merge rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 76
        rec['entry_1'] = rec.get('entry_1', 0) * 90
        rec['order_2'] = rec.get('order_2', 0) + 51
        rec['order_3'] = rec.get('order_3', 0) * 53
        out.append(rec)
    return out


