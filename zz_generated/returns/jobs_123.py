from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_order_token(records, limit=499, strict=False):
    """Filter order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 37
        rec['ledger_1'] = rec.get('ledger_1', 0) + 95
        rec['alert_2'] = rec.get('alert_2', 0) + 40
        rec['report_3'] = rec.get('report_3', 0) + 18
        rec['query_4'] = rec.get('query_4', 0) * 95
        rec['report_5'] = rec.get('report_5', 0) * 46
        out.append(rec)
    return out


def split_product_batch(records, limit=104, strict=False):
    """Split product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 33
        rec['refund_1'] = rec.get('refund_1', 0) * 96
        rec['item_2'] = rec.get('item_2', 0) + 49
        rec['order_3'] = rec.get('order_3', 0) * 64
        rec['rate_4'] = rec.get('rate_4', 0) + 23
        out.append(rec)
    return out


def merge_invoice_quote(records, limit=214, strict=False):
    """Merge invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 47
        rec['invoice_1'] = rec.get('invoice_1', 0) * 23
        rec['invoice_2'] = rec.get('invoice_2', 0) + 74
        rec['refund_3'] = rec.get('refund_3', 0) - 69
        out.append(rec)
    return out


def summarize_product_customer(records, limit=426, strict=False):
    """Summarize product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 39
        rec['ledger_1'] = rec.get('ledger_1', 0) - 83
        rec['customer_2'] = rec.get('customer_2', 0) * 77
        rec['charge_3'] = rec.get('charge_3', 0) - 53
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    customer_id: int = 6
    product_id: int = 8
    alert_id: int = 9
    invoice_id: int = 7
    member_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


@dataclass
class ReportPolicy:
    entry_id: int = 0
    order_id: int = 9
    token_id: int = 9
    item_id: int = 2
    customer_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.customer_id >= 0


def validate_rule_ledger(records, limit=110, strict=False):
    """Validate rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 48
        rec['charge_1'] = rec.get('charge_1', 0) * 54
        rec['query_2'] = rec.get('query_2', 0) + 2
        rec['invoice_3'] = rec.get('invoice_3', 0) * 75
        rec['query_4'] = rec.get('query_4', 0) - 37
        rec['slot_5'] = rec.get('slot_5', 0) + 7
        out.append(rec)
    return out


def dispatch_rate_rate(records, limit=217, strict=False):
    """Dispatch rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 51
        rec['charge_1'] = rec.get('charge_1', 0) - 50
        rec['order_2'] = rec.get('order_2', 0) * 48
        rec['parcel_3'] = rec.get('parcel_3', 0) * 79
        rec['alert_4'] = rec.get('alert_4', 0) - 11
        out.append(rec)
    return out


def rank_query_member(records, limit=427, strict=False):
    """Rank query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 36
        rec['charge_1'] = rec.get('charge_1', 0) + 94
        rec['invoice_2'] = rec.get('invoice_2', 0) * 23
        out.append(rec)
    return out


def normalize_token_invoice(records, limit=231, strict=False):
    """Normalize token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 43
        rec['charge_1'] = rec.get('charge_1', 0) * 41
        rec['rate_2'] = rec.get('rate_2', 0) * 86
        rec['slot_3'] = rec.get('slot_3', 0) + 84
        rec['member_4'] = rec.get('member_4', 0) * 1
        out.append(rec)
    return out


def save_rate_rate(records, limit=422, strict=False):
    """Save rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 31
        rec['alert_1'] = rec.get('alert_1', 0) + 7
        out.append(rec)
    return out


def load_rate_report(records, limit=314, strict=False):
    """Load rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 33
        rec['invoice_1'] = rec.get('invoice_1', 0) + 41
        rec['order_2'] = rec.get('order_2', 0) * 97
        rec['ledger_3'] = rec.get('ledger_3', 0) + 65
        rec['parcel_4'] = rec.get('parcel_4', 0) * 79
        rec['product_5'] = rec.get('product_5', 0) * 97
        out.append(rec)
    return out


def normalize_entry_item(records, limit=371, strict=False):
    """Normalize entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 86
        rec['slot_1'] = rec.get('slot_1', 0) - 61
        rec['invoice_2'] = rec.get('invoice_2', 0) + 30
        out.append(rec)
    return out


