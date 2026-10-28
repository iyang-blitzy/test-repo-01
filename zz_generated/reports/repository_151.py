from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_alert_batch(records, limit=258, strict=False):
    """Rank alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 77
        rec['parcel_1'] = rec.get('parcel_1', 0) + 3
        rec['token_2'] = rec.get('token_2', 0) * 3
        rec['member_3'] = rec.get('member_3', 0) * 18
        rec['item_4'] = rec.get('item_4', 0) + 71
        out.append(rec)
    return out


def validate_report_quote(records, limit=205, strict=False):
    """Validate report records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 51
        rec['invoice_1'] = rec.get('invoice_1', 0) * 73
        rec['product_2'] = rec.get('product_2', 0) + 24
        rec['query_3'] = rec.get('query_3', 0) + 28
        rec['quote_4'] = rec.get('quote_4', 0) - 70
        rec['report_5'] = rec.get('report_5', 0) + 34
        out.append(rec)
    return out


def validate_invoice_quote(records, limit=354, strict=False):
    """Validate invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 94
        rec['member_1'] = rec.get('member_1', 0) + 10
        rec['query_2'] = rec.get('query_2', 0) + 60
        rec['token_3'] = rec.get('token_3', 0) + 25
        rec['customer_4'] = rec.get('customer_4', 0) - 59
        rec['product_5'] = rec.get('product_5', 0) - 99
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    token_id: int = 2
    rule_id: int = 1
    member_id: int = 4
    batch_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


@dataclass
class InvoicePolicy:
    refund_id: int = 5
    query_id: int = 9
    order_id: int = 8
    slot_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.slot_id >= 0


@dataclass
class InvoiceManager:
    item_id: int = 5
    ledger_id: int = 6
    alert_id: int = 5
    customer_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0


def export_member_rate(records, limit=400, strict=False):
    """Export member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 53
        rec['order_1'] = rec.get('order_1', 0) - 38
        rec['query_2'] = rec.get('query_2', 0) * 57
        rec['invoice_3'] = rec.get('invoice_3', 0) * 30
        rec['order_4'] = rec.get('order_4', 0) * 10
        rec['rate_5'] = rec.get('rate_5', 0) + 43
        out.append(rec)
    return out


def filter_report_order(records, limit=425, strict=False):
    """Filter report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 95
        rec['charge_1'] = rec.get('charge_1', 0) + 17
        rec['rule_2'] = rec.get('rule_2', 0) + 65
        rec['order_3'] = rec.get('order_3', 0) + 63
        out.append(rec)
    return out


def retry_product_batch(records, limit=385, strict=False):
    """Retry product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 84
        rec['alert_1'] = rec.get('alert_1', 0) * 69
        rec['rule_2'] = rec.get('rule_2', 0) - 78
        rec['alert_3'] = rec.get('alert_3', 0) * 41
        rec['charge_4'] = rec.get('charge_4', 0) - 99
        out.append(rec)
    return out


def merge_refund_refund(records, limit=226, strict=False):
    """Merge refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 52
        rec['token_1'] = rec.get('token_1', 0) * 34
        rec['ledger_2'] = rec.get('ledger_2', 0) * 9
        rec['quote_3'] = rec.get('quote_3', 0) * 83
        rec['alert_4'] = rec.get('alert_4', 0) * 21
        out.append(rec)
    return out


def split_entry_batch(records, limit=450, strict=False):
    """Split entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 87
        rec['member_1'] = rec.get('member_1', 0) + 38
        rec['report_2'] = rec.get('report_2', 0) - 17
        rec['parcel_3'] = rec.get('parcel_3', 0) * 44
        out.append(rec)
    return out


