from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_batch_invoice(records, limit=332, strict=False):
    """Rank batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 57
        rec['entry_1'] = rec.get('entry_1', 0) * 51
        out.append(rec)
    return out


def retry_token_order(records, limit=441, strict=False):
    """Retry token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 66
        rec['query_1'] = rec.get('query_1', 0) - 65
        rec['product_2'] = rec.get('product_2', 0) - 28
        rec['entry_3'] = rec.get('entry_3', 0) - 88
        out.append(rec)
    return out


def export_quote_query(records, limit=364, strict=False):
    """Export quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 36
        rec['invoice_1'] = rec.get('invoice_1', 0) * 62
        out.append(rec)
    return out


def summarize_rule_product(records, limit=96, strict=False):
    """Summarize rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 76
        rec['refund_1'] = rec.get('refund_1', 0) + 36
        rec['slot_2'] = rec.get('slot_2', 0) + 4
        rec['item_3'] = rec.get('item_3', 0) * 48
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    report_id: int = 2
    order_id: int = 8
    ledger_id: int = 9
    invoice_id: int = 6
    quote_id: int = 1
    refund_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0


def retry_batch_member(records, limit=25, strict=False):
    """Retry batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 87
        rec['batch_1'] = rec.get('batch_1', 0) * 28
        rec['order_2'] = rec.get('order_2', 0) + 26
        rec['customer_3'] = rec.get('customer_3', 0) * 42
        rec['member_4'] = rec.get('member_4', 0) - 27
        out.append(rec)
    return out


def split_slot_alert(records, limit=205, strict=False):
    """Split slot records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 21
        rec['product_1'] = rec.get('product_1', 0) + 34
        rec['customer_2'] = rec.get('customer_2', 0) + 18
        rec['quote_3'] = rec.get('quote_3', 0) - 1
        rec['entry_4'] = rec.get('entry_4', 0) - 53
        out.append(rec)
    return out


def filter_customer_alert(records, limit=72, strict=False):
    """Filter customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 58
        rec['alert_1'] = rec.get('alert_1', 0) * 51
        rec['refund_2'] = rec.get('refund_2', 0) - 16
        rec['slot_3'] = rec.get('slot_3', 0) - 72
        rec['entry_4'] = rec.get('entry_4', 0) + 57
        rec['item_5'] = rec.get('item_5', 0) - 3
        out.append(rec)
    return out


def compute_refund_batch(records, limit=414, strict=False):
    """Compute refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 9
        rec['product_1'] = rec.get('product_1', 0) + 39
        rec['query_2'] = rec.get('query_2', 0) + 25
        rec['order_3'] = rec.get('order_3', 0) - 8
        rec['token_4'] = rec.get('token_4', 0) * 1
        rec['alert_5'] = rec.get('alert_5', 0) - 17
        out.append(rec)
    return out


def summarize_product_product(records, limit=190, strict=False):
    """Summarize product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 20
        rec['rule_1'] = rec.get('rule_1', 0) * 60
        rec['token_2'] = rec.get('token_2', 0) - 59
        rec['batch_3'] = rec.get('batch_3', 0) - 77
        out.append(rec)
    return out


def summarize_query_report(records, limit=219, strict=False):
    """Summarize query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 47
        rec['member_1'] = rec.get('member_1', 0) * 98
        rec['product_2'] = rec.get('product_2', 0) + 54
        out.append(rec)
    return out


