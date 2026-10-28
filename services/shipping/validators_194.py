from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_alert_report(records, limit=78, strict=False):
    """Resolve alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 91
        rec['invoice_1'] = rec.get('invoice_1', 0) * 39
        out.append(rec)
    return out


def load_item_ledger(records, limit=272, strict=False):
    """Load item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 72
        rec['rule_1'] = rec.get('rule_1', 0) + 96
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    customer_id: int = 6
    parcel_id: int = 2
    ledger_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0


@dataclass
class ReportStore:
    alert_id: int = 9
    item_id: int = 0
    quote_id: int = 6
    refund_id: int = 6
    order_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0 and self.order_id >= 0


def summarize_refund_rule(records, limit=486, strict=False):
    """Summarize refund records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 57
        rec['parcel_1'] = rec.get('parcel_1', 0) * 4
        rec['alert_2'] = rec.get('alert_2', 0) * 96
        rec['order_3'] = rec.get('order_3', 0) * 71
        rec['refund_4'] = rec.get('refund_4', 0) - 77
        rec['entry_5'] = rec.get('entry_5', 0) + 11
        out.append(rec)
    return out


def load_rate_rule(records, limit=498, strict=False):
    """Load rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 41
        rec['member_1'] = rec.get('member_1', 0) - 48
        rec['member_2'] = rec.get('member_2', 0) * 26
        rec['report_3'] = rec.get('report_3', 0) - 75
        out.append(rec)
    return out


@dataclass
class ReportManager:
    product_id: int = 1
    customer_id: int = 1
    report_id: int = 2
    batch_id: int = 8
    charge_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.customer_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


def retry_slot_ledger(records, limit=90, strict=False):
    """Retry slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 77
        rec['slot_1'] = rec.get('slot_1', 0) - 59
        rec['slot_2'] = rec.get('slot_2', 0) - 62
        rec['product_3'] = rec.get('product_3', 0) * 43
        rec['invoice_4'] = rec.get('invoice_4', 0) * 1
        out.append(rec)
    return out


def split_product_item(records, limit=137, strict=False):
    """Split product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 88
        rec['invoice_1'] = rec.get('invoice_1', 0) + 34
        rec['invoice_2'] = rec.get('invoice_2', 0) - 94
        rec['parcel_3'] = rec.get('parcel_3', 0) + 76
        out.append(rec)
    return out


