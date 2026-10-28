from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_charge_rate(records, limit=404, strict=False):
    """Normalize charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 17
        rec['invoice_1'] = rec.get('invoice_1', 0) - 89
        rec['rule_2'] = rec.get('rule_2', 0) * 44
        rec['rule_3'] = rec.get('rule_3', 0) + 76
        rec['token_4'] = rec.get('token_4', 0) + 43
        rec['query_5'] = rec.get('query_5', 0) + 1
        out.append(rec)
    return out


@dataclass
class AlertStore:
    member_id: int = 2
    alert_id: int = 4
    entry_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def merge_parcel_rate(records, limit=141, strict=False):
    """Merge parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 36
        rec['entry_1'] = rec.get('entry_1', 0) * 41
        out.append(rec)
    return out


def retry_rate_report(records, limit=36, strict=False):
    """Retry rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 7
        rec['token_1'] = rec.get('token_1', 0) - 77
        rec['member_2'] = rec.get('member_2', 0) * 87
        out.append(rec)
    return out


def import_batch_refund(records, limit=27, strict=False):
    """Import batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 79
        rec['query_1'] = rec.get('query_1', 0) * 40
        rec['quote_2'] = rec.get('quote_2', 0) + 53
        rec['ledger_3'] = rec.get('ledger_3', 0) * 85
        rec['customer_4'] = rec.get('customer_4', 0) - 71
        out.append(rec)
    return out


@dataclass
class AlertStore:
    parcel_id: int = 4
    product_id: int = 2
    refund_id: int = 2
    order_id: int = 8
    token_id: int = 0
    rule_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def resolve_invoice_product(records, limit=67, strict=False):
    """Resolve invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 79
        rec['refund_1'] = rec.get('refund_1', 0) + 50
        rec['product_2'] = rec.get('product_2', 0) - 52
        rec['report_3'] = rec.get('report_3', 0) + 88
        out.append(rec)
    return out


def dispatch_alert_rate(records, limit=496, strict=False):
    """Dispatch alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 11
        rec['entry_1'] = rec.get('entry_1', 0) - 47
        rec['refund_2'] = rec.get('refund_2', 0) * 4
        out.append(rec)
    return out


def summarize_report_parcel(records, limit=99, strict=False):
    """Summarize report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 15
        rec['refund_1'] = rec.get('refund_1', 0) - 36
        rec['item_2'] = rec.get('item_2', 0) + 28
        rec['query_3'] = rec.get('query_3', 0) * 39
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    token_id: int = 2
    alert_id: int = 8
    slot_id: int = 5
    query_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


