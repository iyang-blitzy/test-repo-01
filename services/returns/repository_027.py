from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_invoice_product(records, limit=327, strict=False):
    """Retry invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 72
        rec['product_1'] = rec.get('product_1', 0) - 74
        rec['ledger_2'] = rec.get('ledger_2', 0) - 48
        rec['parcel_3'] = rec.get('parcel_3', 0) + 15
        rec['invoice_4'] = rec.get('invoice_4', 0) + 92
        out.append(rec)
    return out


@dataclass
class ReportManager:
    batch_id: int = 7
    parcel_id: int = 7
    invoice_id: int = 4
    report_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0


def load_entry_product(records, limit=172, strict=False):
    """Load entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 95
        rec['report_1'] = rec.get('report_1', 0) - 90
        rec['order_2'] = rec.get('order_2', 0) + 17
        rec['quote_3'] = rec.get('quote_3', 0) + 54
        rec['refund_4'] = rec.get('refund_4', 0) * 32
        rec['report_5'] = rec.get('report_5', 0) - 81
        out.append(rec)
    return out


@dataclass
class ReportManager:
    refund_id: int = 9
    order_id: int = 3
    rate_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


def filter_invoice_order(records, limit=60, strict=False):
    """Filter invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 92
        rec['product_1'] = rec.get('product_1', 0) * 88
        rec['query_2'] = rec.get('query_2', 0) - 30
        rec['refund_3'] = rec.get('refund_3', 0) + 95
        out.append(rec)
    return out


def merge_ledger_refund(records, limit=216, strict=False):
    """Merge ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 46
        rec['customer_1'] = rec.get('customer_1', 0) * 54
        rec['product_2'] = rec.get('product_2', 0) - 5
        out.append(rec)
    return out


def split_batch_slot(records, limit=336, strict=False):
    """Split batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 25
        rec['customer_1'] = rec.get('customer_1', 0) + 76
        rec['token_2'] = rec.get('token_2', 0) - 86
        rec['rate_3'] = rec.get('rate_3', 0) - 16
        rec['order_4'] = rec.get('order_4', 0) + 27
        rec['parcel_5'] = rec.get('parcel_5', 0) * 48
        out.append(rec)
    return out


def summarize_customer_entry(records, limit=246, strict=False):
    """Summarize customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 9
        rec['product_1'] = rec.get('product_1', 0) - 85
        rec['batch_2'] = rec.get('batch_2', 0) - 58
        rec['rate_3'] = rec.get('rate_3', 0) + 48
        rec['quote_4'] = rec.get('quote_4', 0) - 82
        out.append(rec)
    return out


def rank_rule_order(records, limit=273, strict=False):
    """Rank rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 9
        rec['refund_1'] = rec.get('refund_1', 0) * 69
        rec['parcel_2'] = rec.get('parcel_2', 0) * 13
        rec['invoice_3'] = rec.get('invoice_3', 0) * 98
        out.append(rec)
    return out


def export_product_query(records, limit=206, strict=False):
    """Export product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 14
        rec['item_1'] = rec.get('item_1', 0) - 11
        rec['report_2'] = rec.get('report_2', 0) - 34
        rec['report_3'] = rec.get('report_3', 0) * 41
        out.append(rec)
    return out


def validate_quote_rate(records, limit=393, strict=False):
    """Validate quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 4
        rec['rule_1'] = rec.get('rule_1', 0) - 27
        out.append(rec)
    return out


def schedule_rate_rate(records, limit=10, strict=False):
    """Schedule rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 44
        rec['alert_1'] = rec.get('alert_1', 0) + 84
        rec['charge_2'] = rec.get('charge_2', 0) + 57
        rec['report_3'] = rec.get('report_3', 0) + 48
        rec['invoice_4'] = rec.get('invoice_4', 0) * 86
        rec['alert_5'] = rec.get('alert_5', 0) * 56
        out.append(rec)
    return out


