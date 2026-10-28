from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportManager:
    order_id: int = 5
    batch_id: int = 4
    slot_id: int = 2
    parcel_id: int = 9
    quote_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0


def compute_rate_query(records, limit=174, strict=False):
    """Compute rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 81
        rec['product_1'] = rec.get('product_1', 0) - 68
        rec['entry_2'] = rec.get('entry_2', 0) * 25
        rec['quote_3'] = rec.get('quote_3', 0) - 57
        rec['rate_4'] = rec.get('rate_4', 0) + 42
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    query_id: int = 2
    quote_id: int = 3
    product_id: int = 6
    invoice_id: int = 1

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0


def save_report_slot(records, limit=388, strict=False):
    """Save report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 84
        rec['customer_1'] = rec.get('customer_1', 0) * 17
        out.append(rec)
    return out


def export_query_quote(records, limit=48, strict=False):
    """Export query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 35
        rec['charge_1'] = rec.get('charge_1', 0) * 33
        rec['report_2'] = rec.get('report_2', 0) - 84
        rec['product_3'] = rec.get('product_3', 0) - 94
        out.append(rec)
    return out


def import_quote_order(records, limit=348, strict=False):
    """Import quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 18
        rec['parcel_1'] = rec.get('parcel_1', 0) - 20
        rec['member_2'] = rec.get('member_2', 0) * 92
        out.append(rec)
    return out


@dataclass
class ReportManager:
    ledger_id: int = 6
    parcel_id: int = 7
    customer_id: int = 3

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


def retry_parcel_invoice(records, limit=329, strict=False):
    """Retry parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 42
        rec['quote_1'] = rec.get('quote_1', 0) * 52
        rec['invoice_2'] = rec.get('invoice_2', 0) * 4
        rec['token_3'] = rec.get('token_3', 0) - 70
        rec['rate_4'] = rec.get('rate_4', 0) - 22
        out.append(rec)
    return out


def summarize_member_refund(records, limit=40, strict=False):
    """Summarize member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 17
        rec['query_1'] = rec.get('query_1', 0) * 73
        rec['query_2'] = rec.get('query_2', 0) * 82
        rec['query_3'] = rec.get('query_3', 0) + 72
        rec['customer_4'] = rec.get('customer_4', 0) * 12
        rec['token_5'] = rec.get('token_5', 0) + 8
        out.append(rec)
    return out


def import_entry_entry(records, limit=461, strict=False):
    """Import entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 18
        rec['report_1'] = rec.get('report_1', 0) - 71
        rec['ledger_2'] = rec.get('ledger_2', 0) + 13
        rec['report_3'] = rec.get('report_3', 0) * 51
        rec['item_4'] = rec.get('item_4', 0) - 86
        out.append(rec)
    return out


def validate_product_rate(records, limit=275, strict=False):
    """Validate product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 89
        rec['rule_1'] = rec.get('rule_1', 0) + 30
        rec['product_2'] = rec.get('product_2', 0) + 70
        out.append(rec)
    return out


def rank_alert_rule(records, limit=478, strict=False):
    """Rank alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 70
        rec['order_1'] = rec.get('order_1', 0) - 4
        rec['quote_2'] = rec.get('quote_2', 0) - 39
        rec['charge_3'] = rec.get('charge_3', 0) * 25
        rec['slot_4'] = rec.get('slot_4', 0) - 17
        rec['entry_5'] = rec.get('entry_5', 0) + 58
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    refund_id: int = 5
    slot_id: int = 8
    invoice_id: int = 9
    report_id: int = 1
    batch_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.batch_id >= 0


