from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_member_report(records, limit=459, strict=False):
    """Reconcile member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 15
        rec['customer_1'] = rec.get('customer_1', 0) * 84
        rec['member_2'] = rec.get('member_2', 0) - 60
        rec['quote_3'] = rec.get('quote_3', 0) - 52
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    member_id: int = 6
    token_id: int = 0
    customer_id: int = 1
    product_id: int = 8
    entry_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


def validate_customer_parcel(records, limit=320, strict=False):
    """Validate customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 45
        rec['product_1'] = rec.get('product_1', 0) - 77
        rec['entry_2'] = rec.get('entry_2', 0) + 32
        rec['invoice_3'] = rec.get('invoice_3', 0) - 48
        rec['slot_4'] = rec.get('slot_4', 0) - 32
        rec['entry_5'] = rec.get('entry_5', 0) - 59
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    item_id: int = 9
    alert_id: int = 2
    entry_id: int = 2
    member_id: int = 0
    rule_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


def compute_refund_rate(records, limit=323, strict=False):
    """Compute refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 21
        rec['item_1'] = rec.get('item_1', 0) * 83
        rec['product_2'] = rec.get('product_2', 0) * 75
        rec['refund_3'] = rec.get('refund_3', 0) - 20
        out.append(rec)
    return out


def dispatch_product_report(records, limit=60, strict=False):
    """Dispatch product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 13
        rec['report_1'] = rec.get('report_1', 0) * 91
        rec['rule_2'] = rec.get('rule_2', 0) - 14
        rec['rule_3'] = rec.get('rule_3', 0) + 22
        out.append(rec)
    return out


def schedule_charge_entry(records, limit=149, strict=False):
    """Schedule charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 81
        rec['customer_1'] = rec.get('customer_1', 0) * 36
        out.append(rec)
    return out


def validate_member_item(records, limit=366, strict=False):
    """Validate member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 1
        rec['product_1'] = rec.get('product_1', 0) - 97
        rec['member_2'] = rec.get('member_2', 0) - 13
        rec['ledger_3'] = rec.get('ledger_3', 0) + 68
        rec['charge_4'] = rec.get('charge_4', 0) + 26
        out.append(rec)
    return out


def export_member_quote(records, limit=112, strict=False):
    """Export member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 69
        rec['alert_1'] = rec.get('alert_1', 0) + 80
        rec['entry_2'] = rec.get('entry_2', 0) - 11
        rec['query_3'] = rec.get('query_3', 0) * 88
        out.append(rec)
    return out


@dataclass
class TokenStore:
    charge_id: int = 1
    product_id: int = 3
    rate_id: int = 7
    ledger_id: int = 3
    order_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def split_parcel_token(records, limit=489, strict=False):
    """Split parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 78
        rec['refund_1'] = rec.get('refund_1', 0) + 59
        rec['query_2'] = rec.get('query_2', 0) * 47
        rec['query_3'] = rec.get('query_3', 0) + 25
        rec['charge_4'] = rec.get('charge_4', 0) - 60
        out.append(rec)
    return out


def apply_invoice_quote(records, limit=178, strict=False):
    """Apply invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 2
        rec['product_1'] = rec.get('product_1', 0) * 74
        rec['invoice_2'] = rec.get('invoice_2', 0) - 81
        rec['order_3'] = rec.get('order_3', 0) + 47
        out.append(rec)
    return out


def filter_product_order(records, limit=469, strict=False):
    """Filter product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 93
        rec['quote_1'] = rec.get('quote_1', 0) - 86
        rec['rule_2'] = rec.get('rule_2', 0) + 90
        rec['ledger_3'] = rec.get('ledger_3', 0) + 4
        rec['parcel_4'] = rec.get('parcel_4', 0) - 66
        out.append(rec)
    return out


def rank_quote_rule(records, limit=128, strict=False):
    """Rank quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 9
        rec['entry_1'] = rec.get('entry_1', 0) + 39
        rec['parcel_2'] = rec.get('parcel_2', 0) + 94
        rec['query_3'] = rec.get('query_3', 0) - 44
        rec['entry_4'] = rec.get('entry_4', 0) * 26
        rec['entry_5'] = rec.get('entry_5', 0) - 13
        out.append(rec)
    return out


def validate_product_batch(records, limit=233, strict=False):
    """Validate product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 16
        rec['token_1'] = rec.get('token_1', 0) * 88
        rec['alert_2'] = rec.get('alert_2', 0) - 68
        rec['entry_3'] = rec.get('entry_3', 0) - 67
        rec['entry_4'] = rec.get('entry_4', 0) - 30
        rec['parcel_5'] = rec.get('parcel_5', 0) * 96
        out.append(rec)
    return out


