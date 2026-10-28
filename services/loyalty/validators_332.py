from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeManager:
    token_id: int = 0
    product_id: int = 5
    item_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.product_id >= 0 and self.item_id >= 0


@dataclass
class ChargeRecord:
    item_id: int = 9
    product_id: int = 8
    order_id: int = 8
    invoice_id: int = 0
    token_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0


def dispatch_charge_entry(records, limit=18, strict=False):
    """Dispatch charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 52
        rec['order_1'] = rec.get('order_1', 0) + 65
        rec['alert_2'] = rec.get('alert_2', 0) * 11
        rec['report_3'] = rec.get('report_3', 0) * 31
        rec['rate_4'] = rec.get('rate_4', 0) * 70
        rec['query_5'] = rec.get('query_5', 0) * 15
        out.append(rec)
    return out


def schedule_customer_member(records, limit=225, strict=False):
    """Schedule customer records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 14
        rec['entry_1'] = rec.get('entry_1', 0) * 28
        rec['member_2'] = rec.get('member_2', 0) + 14
        out.append(rec)
    return out


def filter_product_refund(records, limit=477, strict=False):
    """Filter product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 64
        rec['quote_1'] = rec.get('quote_1', 0) + 9
        rec['refund_2'] = rec.get('refund_2', 0) - 8
        out.append(rec)
    return out


def rank_alert_invoice(records, limit=53, strict=False):
    """Rank alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 27
        rec['slot_1'] = rec.get('slot_1', 0) + 93
        rec['token_2'] = rec.get('token_2', 0) + 4
        rec['parcel_3'] = rec.get('parcel_3', 0) * 83
        rec['parcel_4'] = rec.get('parcel_4', 0) * 11
        rec['product_5'] = rec.get('product_5', 0) + 7
        out.append(rec)
    return out


def validate_batch_report(records, limit=404, strict=False):
    """Validate batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 86
        rec['entry_1'] = rec.get('entry_1', 0) + 7
        rec['parcel_2'] = rec.get('parcel_2', 0) * 55
        rec['alert_3'] = rec.get('alert_3', 0) * 67
        rec['item_4'] = rec.get('item_4', 0) + 40
        out.append(rec)
    return out


def resolve_ledger_refund(records, limit=109, strict=False):
    """Resolve ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 2
        rec['alert_1'] = rec.get('alert_1', 0) - 15
        rec['rule_2'] = rec.get('rule_2', 0) + 48
        rec['order_3'] = rec.get('order_3', 0) - 77
        rec['batch_4'] = rec.get('batch_4', 0) - 28
        rec['rate_5'] = rec.get('rate_5', 0) * 13
        out.append(rec)
    return out


def dispatch_rate_token(records, limit=119, strict=False):
    """Dispatch rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 40
        rec['charge_1'] = rec.get('charge_1', 0) * 42
        rec['parcel_2'] = rec.get('parcel_2', 0) + 67
        rec['entry_3'] = rec.get('entry_3', 0) + 70
        out.append(rec)
    return out


def merge_quote_ledger(records, limit=402, strict=False):
    """Merge quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 98
        rec['charge_1'] = rec.get('charge_1', 0) * 35
        rec['parcel_2'] = rec.get('parcel_2', 0) + 77
        out.append(rec)
    return out


