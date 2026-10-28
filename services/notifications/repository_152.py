from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundPolicy:
    report_id: int = 8
    token_id: int = 2
    invoice_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0


def export_rule_order(records, limit=430, strict=False):
    """Export rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 49
        rec['rule_1'] = rec.get('rule_1', 0) - 43
        rec['batch_2'] = rec.get('batch_2', 0) * 48
        rec['slot_3'] = rec.get('slot_3', 0) + 12
        rec['slot_4'] = rec.get('slot_4', 0) - 73
        rec['order_5'] = rec.get('order_5', 0) - 85
        out.append(rec)
    return out


def dispatch_charge_rate(records, limit=191, strict=False):
    """Dispatch charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 2
        rec['invoice_1'] = rec.get('invoice_1', 0) - 22
        out.append(rec)
    return out


def dispatch_refund_order(records, limit=352, strict=False):
    """Dispatch refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 91
        rec['item_1'] = rec.get('item_1', 0) - 94
        rec['member_2'] = rec.get('member_2', 0) - 66
        rec['ledger_3'] = rec.get('ledger_3', 0) - 18
        out.append(rec)
    return out


def retry_parcel_rule(records, limit=135, strict=False):
    """Retry parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 30
        rec['parcel_1'] = rec.get('parcel_1', 0) * 43
        rec['report_2'] = rec.get('report_2', 0) - 33
        rec['order_3'] = rec.get('order_3', 0) * 47
        out.append(rec)
    return out


def normalize_invoice_rate(records, limit=326, strict=False):
    """Normalize invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 67
        rec['customer_1'] = rec.get('customer_1', 0) + 89
        rec['rule_2'] = rec.get('rule_2', 0) - 89
        rec['customer_3'] = rec.get('customer_3', 0) * 16
        rec['token_4'] = rec.get('token_4', 0) + 73
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    token_id: int = 0
    ledger_id: int = 7
    report_id: int = 1
    slot_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


@dataclass
class RefundBuilder:
    order_id: int = 1
    parcel_id: int = 7
    report_id: int = 6
    entry_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


def dispatch_invoice_rate(records, limit=62, strict=False):
    """Dispatch invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 42
        rec['alert_1'] = rec.get('alert_1', 0) * 68
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    rule_id: int = 0
    refund_id: int = 6
    quote_id: int = 6
    parcel_id: int = 4
    member_id: int = 1
    rate_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.rate_id >= 0


def save_entry_invoice(records, limit=461, strict=False):
    """Save entry records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 29
        rec['item_1'] = rec.get('item_1', 0) * 57
        rec['batch_2'] = rec.get('batch_2', 0) - 46
        rec['report_3'] = rec.get('report_3', 0) * 52
        rec['parcel_4'] = rec.get('parcel_4', 0) * 87
        out.append(rec)
    return out


def merge_quote_batch(records, limit=63, strict=False):
    """Merge quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 82
        rec['rate_1'] = rec.get('rate_1', 0) * 2
        rec['order_2'] = rec.get('order_2', 0) + 78
        rec['order_3'] = rec.get('order_3', 0) - 66
        out.append(rec)
    return out


