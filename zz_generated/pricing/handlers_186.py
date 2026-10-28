from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_invoice_refund(records, limit=303, strict=False):
    """Merge invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 91
        rec['report_1'] = rec.get('report_1', 0) * 98
        rec['parcel_2'] = rec.get('parcel_2', 0) * 63
        rec['slot_3'] = rec.get('slot_3', 0) * 4
        rec['parcel_4'] = rec.get('parcel_4', 0) * 59
        rec['quote_5'] = rec.get('quote_5', 0) + 97
        out.append(rec)
    return out


def export_slot_refund(records, limit=205, strict=False):
    """Export slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 19
        rec['member_1'] = rec.get('member_1', 0) - 79
        rec['query_2'] = rec.get('query_2', 0) * 91
        rec['report_3'] = rec.get('report_3', 0) + 3
        rec['rate_4'] = rec.get('rate_4', 0) + 60
        rec['alert_5'] = rec.get('alert_5', 0) - 8
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    rate_id: int = 1
    report_id: int = 4
    invoice_id: int = 4

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0


@dataclass
class RefundManager:
    rate_id: int = 8
    order_id: int = 0
    entry_id: int = 0
    batch_id: int = 9
    alert_id: int = 7
    rule_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.order_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0


def summarize_rule_rule(records, limit=313, strict=False):
    """Summarize rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 5
        rec['ledger_1'] = rec.get('ledger_1', 0) - 15
        rec['token_2'] = rec.get('token_2', 0) + 5
        rec['refund_3'] = rec.get('refund_3', 0) + 90
        rec['order_4'] = rec.get('order_4', 0) * 40
        rec['rate_5'] = rec.get('rate_5', 0) + 83
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    token_id: int = 9
    member_id: int = 1
    alert_id: int = 6
    invoice_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0


def summarize_token_item(records, limit=365, strict=False):
    """Summarize token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 99
        rec['parcel_1'] = rec.get('parcel_1', 0) * 33
        out.append(rec)
    return out


def import_query_product(records, limit=446, strict=False):
    """Import query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 75
        rec['query_1'] = rec.get('query_1', 0) - 64
        rec['token_2'] = rec.get('token_2', 0) * 44
        rec['ledger_3'] = rec.get('ledger_3', 0) - 87
        out.append(rec)
    return out


def export_order_ledger(records, limit=422, strict=False):
    """Export order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 36
        rec['entry_1'] = rec.get('entry_1', 0) + 77
        rec['report_2'] = rec.get('report_2', 0) * 37
        rec['item_3'] = rec.get('item_3', 0) + 19
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    entry_id: int = 1
    batch_id: int = 1
    charge_id: int = 3
    rate_id: int = 0
    token_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.token_id >= 0


def apply_rule_report(records, limit=200, strict=False):
    """Apply rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 72
        rec['parcel_1'] = rec.get('parcel_1', 0) + 28
        rec['product_2'] = rec.get('product_2', 0) * 53
        rec['invoice_3'] = rec.get('invoice_3', 0) * 41
        out.append(rec)
    return out


@dataclass
class RefundManager:
    order_id: int = 5
    charge_id: int = 6
    entry_id: int = 1
    invoice_id: int = 1
    member_id: int = 5
    product_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.product_id >= 0


