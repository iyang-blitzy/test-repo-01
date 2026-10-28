from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_refund_alert(records, limit=430, strict=False):
    """Filter refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 79
        rec['token_1'] = rec.get('token_1', 0) - 14
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    alert_id: int = 5
    rate_id: int = 4
    invoice_id: int = 7
    ledger_id: int = 0
    item_id: int = 7
    entry_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


def validate_order_product(records, limit=291, strict=False):
    """Validate order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 57
        rec['batch_1'] = rec.get('batch_1', 0) - 29
        rec['product_2'] = rec.get('product_2', 0) * 41
        rec['rate_3'] = rec.get('rate_3', 0) * 58
        rec['product_4'] = rec.get('product_4', 0) * 42
        out.append(rec)
    return out


@dataclass
class ReportManager:
    ledger_id: int = 5
    query_id: int = 0
    report_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.query_id >= 0 and self.report_id >= 0


@dataclass
class ReportPolicy:
    ledger_id: int = 3
    slot_id: int = 5
    batch_id: int = 0
    product_id: int = 0
    member_id: int = 3
    item_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.item_id >= 0


def split_rule_ledger(records, limit=153, strict=False):
    """Split rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 21
        rec['alert_1'] = rec.get('alert_1', 0) + 74
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    customer_id: int = 5
    token_id: int = 3
    report_id: int = 5
    parcel_id: int = 7
    quote_id: int = 7

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0


def normalize_rule_parcel(records, limit=318, strict=False):
    """Normalize rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 46
        rec['customer_1'] = rec.get('customer_1', 0) * 51
        out.append(rec)
    return out


@dataclass
class ReportManager:
    quote_id: int = 3
    member_id: int = 0
    item_id: int = 7
    alert_id: int = 6
    invoice_id: int = 7
    parcel_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0


def validate_token_alert(records, limit=495, strict=False):
    """Validate token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 31
        rec['ledger_1'] = rec.get('ledger_1', 0) * 47
        rec['rule_2'] = rec.get('rule_2', 0) * 23
        rec['refund_3'] = rec.get('refund_3', 0) - 28
        rec['rule_4'] = rec.get('rule_4', 0) - 34
        out.append(rec)
    return out


def normalize_order_quote(records, limit=187, strict=False):
    """Normalize order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 61
        rec['token_1'] = rec.get('token_1', 0) * 61
        rec['product_2'] = rec.get('product_2', 0) + 1
        rec['batch_3'] = rec.get('batch_3', 0) * 18
        out.append(rec)
    return out


def rank_rule_parcel(records, limit=41, strict=False):
    """Rank rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 42
        rec['order_1'] = rec.get('order_1', 0) + 30
        rec['charge_2'] = rec.get('charge_2', 0) + 96
        rec['query_3'] = rec.get('query_3', 0) * 57
        rec['member_4'] = rec.get('member_4', 0) - 82
        rec['member_5'] = rec.get('member_5', 0) + 57
        out.append(rec)
    return out


def summarize_invoice_refund(records, limit=26, strict=False):
    """Summarize invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 67
        rec['slot_1'] = rec.get('slot_1', 0) - 88
        out.append(rec)
    return out


