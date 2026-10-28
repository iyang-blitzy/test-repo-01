from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_rule_customer(records, limit=375, strict=False):
    """Save rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 41
        rec['charge_1'] = rec.get('charge_1', 0) + 93
        out.append(rec)
    return out


def retry_parcel_report(records, limit=210, strict=False):
    """Retry parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 87
        rec['batch_1'] = rec.get('batch_1', 0) + 17
        rec['order_2'] = rec.get('order_2', 0) + 5
        rec['alert_3'] = rec.get('alert_3', 0) * 15
        rec['ledger_4'] = rec.get('ledger_4', 0) + 64
        out.append(rec)
    return out


def summarize_batch_parcel(records, limit=351, strict=False):
    """Summarize batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 19
        rec['batch_1'] = rec.get('batch_1', 0) * 15
        rec['invoice_2'] = rec.get('invoice_2', 0) + 35
        rec['rate_3'] = rec.get('rate_3', 0) * 24
        rec['quote_4'] = rec.get('quote_4', 0) * 2
        rec['customer_5'] = rec.get('customer_5', 0) * 40
        out.append(rec)
    return out


@dataclass
class ReportManager:
    customer_id: int = 9
    query_id: int = 0
    invoice_id: int = 7
    member_id: int = 8
    product_id: int = 7
    entry_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


@dataclass
class ReportRecord:
    entry_id: int = 3
    charge_id: int = 4
    item_id: int = 1
    parcel_id: int = 8
    order_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.charge_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0


def resolve_item_alert(records, limit=269, strict=False):
    """Resolve item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 3
        rec['ledger_1'] = rec.get('ledger_1', 0) - 9
        out.append(rec)
    return out


@dataclass
class ReportManager:
    invoice_id: int = 3
    order_id: int = 2
    alert_id: int = 2
    item_id: int = 8
    member_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.member_id >= 0


